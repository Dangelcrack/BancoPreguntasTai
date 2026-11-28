from collections import Counter

from funciones.almacenamiento import ruta_dato, leer_json, guardar_json
from funciones.configuracion import NUM_TEMAS
from funciones.gestor_historial import cargar_historial, estadisticas_por_tema
from funciones.gestor_preguntas import cargar_preguntas

# Archivo donde se guardan los nombres que el usuario da a los temas
RUTA_ARCHIVO = ruta_dato("temas.json")

LONGITUD_MAXIMA_NOMBRE = 100


# Cargar los nombres de los temas ({"1": "Constitución", ...})
def cargar_nombres():

    nombres = leer_json(RUTA_ARCHIVO, {})

    if not isinstance(nombres, dict):
        return {}

    return nombres


# Guardar el nombre de un tema. Si el nombre está vacío, se quita.
def guardar_nombre(tema, nombre):

    if not isinstance(tema, int) or tema < 1:
        raise ValueError("El número de tema no es válido.")

    nombre = " ".join(nombre.split())[:LONGITUD_MAXIMA_NOMBRE]

    nombres = cargar_nombres()

    if nombre:
        nombres[str(tema)] = nombre
    else:
        nombres.pop(str(tema), None)

    guardar_json(RUTA_ARCHIVO, nombres)

    return nombre


# Obtener el resumen de todos los temas: nombre, número de preguntas y
# porcentaje de acierto acumulado en los simulacros.
# Si alguna pregunta tiene un tema fuera del temario, también se incluye
# para que nunca quede oculta.
def resumen_temas():

    preguntas = cargar_preguntas()
    nombres = cargar_nombres()
    rendimiento = estadisticas_por_tema(cargar_historial())

    preguntas_por_tema = Counter(pregunta["tema"] for pregunta in preguntas)

    temas = sorted(set(range(1, NUM_TEMAS + 1)) | set(preguntas_por_tema))

    resumen = []

    for tema in temas:

        datos = rendimiento.get(tema, {"respondidas": 0, "aciertos": 0})

        if datos["respondidas"] > 0:
            porcentaje = datos["aciertos"] / datos["respondidas"] * 100
        else:
            porcentaje = None

        resumen.append({
            "tema": tema,
            "nombre": nombres.get(str(tema), ""),
            "preguntas": preguntas_por_tema.get(tema, 0),
            "respondidas": datos["respondidas"],
            "porcentaje": porcentaje
        })

    return resumen
