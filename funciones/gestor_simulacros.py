
import random

from funciones.gestor_preguntas import cargar_preguntas


# Obtener las preguntas disponibles para un simulacro
def obtener_preguntas_simulacro(tema=None, cantidad=None):

    # Cargar todas las preguntas
    preguntas = cargar_preguntas()

    # Si se ha seleccionado un tema, filtrar las preguntas
    if tema is not None:
        preguntas = [
            pregunta for pregunta in preguntas
            if pregunta["tema"] == tema
        ]

    # Mezclar las preguntas aleatoriamente
    random.shuffle(preguntas)

    # Limitar la cantidad de preguntas si se ha indicado
    if cantidad is not None:
        preguntas = preguntas[:cantidad]

    return preguntas
