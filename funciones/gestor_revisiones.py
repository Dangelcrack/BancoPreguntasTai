
import json
import os

RUTA_ARCHIVO = os.path.join("data", "revisiones_similares.json")


def cargar_revisiones():
    # Comprobar si existe el archivo
    if not os.path.exists(RUTA_ARCHIVO):
        os.makedirs("data", exist_ok=True)

        with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump([], archivo, indent=4)

        return []

    # Cargar las revisiones guardadas
    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_revisiones(revisiones):
    # Crear la carpeta si no existe
    os.makedirs("data", exist_ok=True)

    # Guardar las revisiones
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(revisiones, archivo, indent=4, ensure_ascii=False)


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
