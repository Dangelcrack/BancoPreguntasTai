
import tkinter as tk
from tkinter import ttk


class VentanaSimulacros:

    def __init__(self, ventana):

        self.ventana = ventana

        # Configuración de la ventana
        self.ventana.title("Simulacros TAI")
        self.ventana.geometry("500x400")
        self.ventana.resizable(False, False)

        # Título
        titulo = tk.Label(
            ventana,
            text="Configurar simulacro",
            font=("Arial", 18, "bold")
        )
        titulo.pack(pady=20)

        # Seleccionar modalidad
        tk.Label(
            ventana,
            text="Modalidad:"
        ).pack()

        self.modalidad = ttk.Combobox(
            ventana,
            values=["Por tema", "Global"],
            state="readonly"
        )
        self.modalidad.pack(pady=5)
        self.modalidad.current(0)

        # Seleccionar tema
        self.etiqueta_tema = tk.Label(
            ventana,
            text="Selecciona un tema:"
        )
        self.etiqueta_tema.pack(pady=5)

        self.tema = ttk.Combobox(
            ventana,
            values=[f"Tema {i}" for i in range(1, 35)],
            state="readonly"
        )
        self.tema.pack(pady=5)
        self.tema.current(0)

        # Seleccionar cantidad de preguntas
        tk.Label(
            ventana,
            text="Número de preguntas:"
        ).pack(pady=10)

        self.cantidad = ttk.Combobox(
            ventana,
            values=["10", "20", "50", "100", "Todas"],
            state="readonly"
        )
        self.cantidad.pack(pady=5)
        self.cantidad.current(0)

        # Botón comenzar
        boton_comenzar = tk.Button(
            ventana,
            text="Comenzar simulacro",
            command=self.comenzar_simulacro
        )
        boton_comenzar.pack(pady=25)

        # Detectar cambios de modalidad
        self.modalidad.bind(
            "<<ComboboxSelected>>",
            self.cambiar_modalidad
        )

    # Mostrar u ocultar selección de tema
    def cambiar_modalidad(self, evento=None):

        if self.modalidad.get() == "Global":

            self.etiqueta_tema.pack_forget()
            self.tema.pack_forget()

        else:

            self.etiqueta_tema.pack(pady=5)
            self.tema.pack(pady=5)

    # Iniciar simulacro
    def comenzar_simulacro(self):

        print("Modalidad:", self.modalidad.get())
        print("Tema:", self.tema.get())
        print("Cantidad:", self.cantidad.get())
