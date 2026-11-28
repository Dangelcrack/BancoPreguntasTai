
import re
import unicodedata
from difflib import SequenceMatcher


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


# Buscar parejas de preguntas que puedan ser similares
def buscar_preguntas_similares(preguntas, umbral=0.65):

    similares = []

    # Comparar cada pregunta con las siguientes
    for i in range(len(preguntas)):

        for j in range(i + 1, len(preguntas)):

            pregunta1 = preguntas[i]
            pregunta2 = preguntas[j]

            # Calcular la similitud entre los enunciados
            similitud = calcular_similitud(
                pregunta1["pregunta"],
                pregunta2["pregunta"]
            )

            # Guardar las parejas que superen el umbral
            if similitud >= umbral:

                similares.append({
                    "id1": pregunta1["id"],
                    "id2": pregunta2["id"],
                    "pregunta1": pregunta1["pregunta"],
                    "pregunta2": pregunta2["pregunta"],
                    "similitud": round(similitud * 100, 2)
                })

    # Mostrar primero las parejas más parecidas
    similares.sort(
        key=lambda pareja: pareja["similitud"],
        reverse=True
    )

    return similares
