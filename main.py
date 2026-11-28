
import tkinter as tk

from interfaz.ventana_principal import VentanaPrincipal


# Crear la ventana principal
ventana = tk.Tk()

# Inicializar la aplicación
app = VentanaPrincipal(ventana)

# Mantener la ventana abierta
ventana.mainloop()
