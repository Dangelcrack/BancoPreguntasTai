from funciones.almacenamiento import ruta_dato, leer_json, guardar_json

RUTA_ARCHIVO = ruta_dato("revisiones_similares.json")


def cargar_revisiones():

    # Cargar las revisiones guardadas (se crea el archivo si no existe)
    return leer_json(RUTA_ARCHIVO, [])


def guardar_revisiones(revisiones):

    guardar_json(RUTA_ARCHIVO, revisiones)


def guardar_revision(id1, id2, estado):
    revisiones = cargar_revisiones()

    # Ordenar los ID para identificar siempre la misma pareja
    if id1 > id2:
        id1, id2 = id2, id1

    # Buscar si ya existe una revisión de esta pareja
    for revision in revisiones:
        if revision["id1"] == id1 and revision["id2"] == id2:
            revision["estado"] = estado
            guardar_revisiones(revisiones)
            return

    # Si no existe, crear una nueva revisión
    revisiones.append({
        "id1": id1,
        "id2": id2,
        "estado": estado
    })

    guardar_revisiones(revisiones)


# Eliminar todas las revisiones en las que aparezca una pregunta
def eliminar_revisiones_de_pregunta(id_pregunta):

    revisiones = cargar_revisiones()

    restantes = [
        revision for revision in revisiones
        if id_pregunta not in (revision["id1"], revision["id2"])
    ]

    if len(restantes) != len(revisiones):
        guardar_revisiones(restantes)

    return len(revisiones) - len(restantes)


# Eliminar las revisiones que apunten a preguntas que ya no existen
def limpiar_revisiones_huerfanas(ids_validos):

    ids_validos = set(ids_validos)

    revisiones = cargar_revisiones()

    restantes = [
        revision for revision in revisiones
        if revision["id1"] in ids_validos
        and revision["id2"] in ids_validos
    ]

    if len(restantes) != len(revisiones):
        guardar_revisiones(restantes)

    return len(revisiones) - len(restantes)
