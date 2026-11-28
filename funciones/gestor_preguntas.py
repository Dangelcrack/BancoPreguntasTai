
import json
import os

# Ruta del archivo donde guardaremos las preguntas
RUTA_ARCHIVO = os.path.join("data", "preguntas.json")


# Cargar todas las preguntas del archivo JSON
def cargar_preguntas():

    # Comprobar si existe el archivo
    if not os.path.exists(RUTA_ARCHIVO):

        # Crear la carpeta data si no existe
        os.makedirs("data", exist_ok=True)

        # Crear un archivo JSON vacío
        with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump([], archivo, indent=4, ensure_ascii=False)

        return []

    # Abrir el archivo y leer las preguntas
    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        preguntas = json.load(archivo)

    return preguntas


# Guardar todas las preguntas en el archivo JSON
def guardar_preguntas(preguntas):

    # Crear la carpeta data si no existe
    os.makedirs("data", exist_ok=True)

    # Guardar las preguntas
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(preguntas, archivo, indent=4, ensure_ascii=False)


# Añadir una pregunta nueva
def anadir_pregunta(pregunta):

    # Recuperar las preguntas existentes
    preguntas = cargar_preguntas()

    # Generar un identificador nuevo
    if len(preguntas) == 0:
        nuevo_id = 1
    else:
        nuevo_id = max(p["id"] for p in preguntas) + 1

    # Asignar el identificador a la pregunta
    pregunta["id"] = nuevo_id

    # Añadir la pregunta a la lista
    preguntas.append(pregunta)

    # Guardar los cambios
    guardar_preguntas(preguntas)


# Editar una pregunta existente
def editar_pregunta(id_pregunta, nuevos_datos):

    preguntas = cargar_preguntas()

    # Buscar la pregunta por su identificador
    for pregunta in preguntas:

        if pregunta["id"] == id_pregunta:

            # Actualizar sus datos sin cambiar el identificador
            nuevos_datos["id"] = id_pregunta

            indice = preguntas.index(pregunta)
            preguntas[indice] = nuevos_datos

            guardar_preguntas(preguntas)
            return True

    return False


# Eliminar una pregunta
def eliminar_pregunta(id_pregunta):

    preguntas = cargar_preguntas()

    # Crear una lista sin la pregunta seleccionada
    nuevas_preguntas = [
        pregunta for pregunta in preguntas
        if pregunta["id"] != id_pregunta
    ]

    # Comprobar si se ha eliminado alguna pregunta
    if len(nuevas_preguntas) == len(preguntas):
        return False

    guardar_preguntas(nuevas_preguntas)

    return True
