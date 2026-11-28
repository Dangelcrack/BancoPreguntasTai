from funciones.almacenamiento import ruta_dato, leer_json, guardar_json
from funciones.gestor_revisiones import eliminar_revisiones_de_pregunta

# Archivos donde guardamos las preguntas y el último identificador usado
RUTA_ARCHIVO = ruta_dato("preguntas.json")
RUTA_CONTADOR = ruta_dato("contador_ids.json")


# Cargar todas las preguntas del archivo JSON
def cargar_preguntas():

    # Si el archivo no existe, se crea vacío
    return leer_json(RUTA_ARCHIVO, [])


# Guardar todas las preguntas en el archivo JSON
def guardar_preguntas(preguntas):

    guardar_json(RUTA_ARCHIVO, preguntas)


# Generar un identificador que nunca se haya usado antes.
# Se guarda el último ID entregado para que, aunque se borre la pregunta
# con el ID más alto, ese número no se vuelva a reutilizar.
def generar_id(preguntas):

    contador = leer_json(RUTA_CONTADOR, {"ultimo_id": 0})

    mayor_actual = max((p["id"] for p in preguntas), default=0)

    nuevo_id = max(contador.get("ultimo_id", 0), mayor_actual) + 1

    guardar_json(RUTA_CONTADOR, {"ultimo_id": nuevo_id})

    return nuevo_id


# Añadir una pregunta nueva
def anadir_pregunta(pregunta):

    # Recuperar las preguntas existentes
    preguntas = cargar_preguntas()

    # Asignar un identificador nuevo a la pregunta
    pregunta["id"] = generar_id(preguntas)

    # Añadir la pregunta a la lista
    preguntas.append(pregunta)

    # Guardar los cambios
    guardar_preguntas(preguntas)


# Editar una pregunta existente
def editar_pregunta(id_pregunta, nuevos_datos):

    preguntas = cargar_preguntas()

    # Buscar la pregunta por su identificador
    for indice, pregunta in enumerate(preguntas):

        if pregunta["id"] == id_pregunta:

            # Actualizar sus datos sin cambiar el identificador
            nuevos_datos["id"] = id_pregunta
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

    # Borrar también las revisiones de similitud que hacían referencia a ella
    eliminar_revisiones_de_pregunta(id_pregunta)

    return True
