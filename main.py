import tkinter as tk

from funciones.gestor_preguntas import cargar_preguntas
from funciones.gestor_revisiones import limpiar_revisiones_huerfanas
from interfaz.ventana_principal import VentanaPrincipal


# Eliminar revisiones de preguntas que ya no existen
limpiar_revisiones_huerfanas(
    pregunta["id"] for pregunta in cargar_preguntas()
)

# Crear la ventana principal
ventana = tk.Tk()

# Inicializar la aplicación
app = VentanaPrincipal(ventana)

# Mantener la ventana abierta
ventana.mainloop()
