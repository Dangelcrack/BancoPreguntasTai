from datetime import datetime

from funciones.almacenamiento import ruta_dato, leer_json, guardar_json
from funciones.configuracion import PENALIZACION_ERROR

RUTA_ARCHIVO = ruta_dato("historial_simulacros.json")


# Calcular el resultado de un simulacro.
# respuestas_usuario guarda la letra elegida usando como clave la posición
# de la pregunta dentro del simulacro. Las preguntas sin clave están en blanco.
def calcular_resultado(preguntas, respuestas_usuario):

    aciertos = 0
    errores = 0
    blancas = 0
    detalle = []

    for indice, pregunta in enumerate(preguntas):

        respuesta = respuestas_usuario.get(indice)

        if respuesta is None:
            blancas += 1

        elif respuesta == pregunta["correcta"]:
            aciertos += 1

        else:
            errores += 1

        detalle.append({
            "id": pregunta["id"],
            "tema": pregunta["tema"],
            "respuesta": respuesta,
            "correcta": pregunta["correcta"]
        })

    total = len(preguntas)

    # Puntuación restando la penalización de los errores
    puntuacion = aciertos - errores * PENALIZACION_ERROR

    if total > 0:
        porcentaje = aciertos / total * 100
        nota_sobre_10 = max(puntuacion, 0) / total * 10
    else:
        porcentaje = 0
        nota_sobre_10 = 0

    return {
        "total": total,
        "aciertos": aciertos,
        "errores": errores,
        "blancas": blancas,
        "porcentaje": round(porcentaje, 2),
        "penalizacion": PENALIZACION_ERROR,
        "puntuacion": round(puntuacion, 2),
        "nota_sobre_10": round(nota_sobre_10, 2),
        "detalle": detalle
    }


# Cargar todos los intentos guardados
def cargar_historial():

    return leer_json(RUTA_ARCHIVO, [])


# Guardar un intento nuevo en el historial
def guardar_intento(descripcion, resultado):

    historial = cargar_historial()

    intento = dict(resultado)
    intento["fecha"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    intento["simulacro"] = descripcion

    historial.append(intento)

    guardar_json(RUTA_ARCHIVO, historial)


# Obtener el rendimiento acumulado de cada tema.
# Las preguntas en blanco no se cuentan como respondidas.
def estadisticas_por_tema(historial):

    temas = {}

    for intento in historial:

        for respuesta in intento.get("detalle", []):

            if respuesta["respuesta"] is None:
                continue

            datos = temas.setdefault(
                respuesta["tema"],
                {"respondidas": 0, "aciertos": 0}
            )

            datos["respondidas"] += 1

            if respuesta["respuesta"] == respuesta["correcta"]:
                datos["aciertos"] += 1

    return dict(sorted(temas.items()))
