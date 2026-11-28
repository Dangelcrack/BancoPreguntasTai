
import hashlib
import re
import unicodedata
from difflib import SequenceMatcher

from funciones.almacenamiento import ruta_dato, leer_json, guardar_json

# Archivo donde se guardan las comparaciones ya calculadas
RUTA_CACHE = ruta_dato("cache_similares.json")
VERSION_CACHE = 1


# Preparar el texto para poder compararlo
def normalizar_texto(texto):

    # Pasar todo a minúsculas
    texto = texto.lower()

    # Eliminar tildes
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(
        caracter for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    # Eliminar signos de puntuación
    texto = re.sub(r"[^\w\s]", "", texto)

    # Eliminar espacios sobrantes
    texto = " ".join(texto.split())

    return texto


# Calcular cuánto se parecen dos preguntas
def calcular_similitud(pregunta1, pregunta2):

    texto1 = normalizar_texto(pregunta1)
    texto2 = normalizar_texto(pregunta2)

    similitud = SequenceMatcher(
        None,
        texto1,
        texto2
    ).ratio()

    return similitud


# Obtener una huella corta del enunciado normalizado.
# Sirve para saber si una pregunta ha cambiado desde la última búsqueda.
def calcular_huella(texto_normalizado):

    return hashlib.md5(texto_normalizado.encode("utf-8")).hexdigest()


# Leer la caché de comparaciones anteriores.
# Solo es válida si se calculó con el mismo umbral.
def cargar_cache(umbral):

    try:
        cache = leer_json(RUTA_CACHE, {})
    except (OSError, ValueError):
        return {}

    if (
        not isinstance(cache, dict)
        or cache.get("version") != VERSION_CACHE
        or cache.get("umbral") != umbral
    ):
        return {}

    return cache


# Buscar parejas de preguntas que puedan ser similares.
# Comparar todas las parejas es lento, así que se guardan los resultados:
# en las siguientes búsquedas solo se comparan las preguntas nuevas o
# editadas con el resto. El resultado es el mismo que comparando todo.
def buscar_preguntas_similares(preguntas, umbral=0.65, usar_cache=True):

    # Normalizar cada enunciado una sola vez (y no en cada comparación)
    textos = [
        normalizar_texto(pregunta["pregunta"])
        for pregunta in preguntas
    ]

    huellas = {
        str(pregunta["id"]): calcular_huella(texto)
        for pregunta, texto in zip(preguntas, textos)
    }

    indice_por_id = {
        pregunta["id"]: indice
        for indice, pregunta in enumerate(preguntas)
    }

    # Recuperar lo que ya se calculó en búsquedas anteriores
    cache = cargar_cache(umbral) if usar_cache else {}

    huellas_previas = cache.get("huellas", {})

    # Preguntas que no estaban en la caché o cuyo enunciado ha cambiado
    pendientes = {
        indice
        for indice, pregunta in enumerate(preguntas)
        if huellas_previas.get(str(pregunta["id"]))
        != huellas[str(pregunta["id"])]
    }

    # El resultado de una comparación depende del orden de los dos textos.
    # Si alguna pareja guardada ha cambiado de orden, se vuelve a calcular.
    for pareja in cache.get("parejas", []):

        i = indice_por_id.get(pareja["id1"])
        j = indice_por_id.get(pareja["id2"])

        if i is not None and j is not None and i > j:
            pendientes.update((i, j))

    coincidencias = []

    # Reutilizar las parejas en las que ninguna pregunta ha cambiado
    for pareja in cache.get("parejas", []):

        i = indice_por_id.get(pareja["id1"])
        j = indice_por_id.get(pareja["id2"])

        if i is None or j is None:
            continue

        if i in pendientes or j in pendientes:
            continue

        coincidencias.append((i, j, pareja["ratio"]))

    comparador = SequenceMatcher(None)

    # SequenceMatcher prepara el segundo texto una vez y lo reutiliza,
    # así que lo dejamos fijo mientras recorremos los anteriores
    for j in range(1, len(preguntas)):

        comparador.set_seq2(textos[j])

        for i in range(j):

            # Si ninguna de las dos ha cambiado, ya está en la caché
            if i not in pendientes and j not in pendientes:
                continue

            comparador.set_seq1(textos[i])

            # Descartar rápido las parejas que no pueden llegar al umbral.
            # Ambos cálculos son cotas superiores de ratio(), por lo que
            # el resultado final es exactamente el mismo que sin ellos.
            if comparador.real_quick_ratio() < umbral:
                continue

            if comparador.quick_ratio() < umbral:
                continue

            similitud = comparador.ratio()

            # Guardar las parejas que superen el umbral
            if similitud >= umbral:
                coincidencias.append((i, j, similitud))

    # Guardar la caché para la próxima vez
    if usar_cache:

        try:
            guardar_json(RUTA_CACHE, {
                "version": VERSION_CACHE,
                "umbral": umbral,
                "huellas": huellas,
                "parejas": [
                    {
                        "id1": preguntas[i]["id"],
                        "id2": preguntas[j]["id"],
                        "ratio": similitud
                    }
                    for i, j, similitud in coincidencias
                ]
            })
        except OSError:
            # La caché es opcional: si no se puede guardar, no pasa nada
            pass

    # Mostrar primero las parejas más parecidas
    # (a igual similitud, se mantiene el orden original de las preguntas)
    coincidencias.sort(key=lambda c: (-c[2], c[0], c[1]))

    similares = []

    for i, j, similitud in coincidencias:

        pregunta1 = preguntas[i]
        pregunta2 = preguntas[j]

        similares.append({
            "id1": pregunta1["id"],
            "id2": pregunta2["id"],
            "pregunta1": pregunta1["pregunta"],
            "pregunta2": pregunta2["pregunta"],
            "similitud": round(similitud * 100, 2)
        })

    return similares
