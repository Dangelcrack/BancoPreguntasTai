import tkinter as tk
from tkinter import ttk, messagebox

from funciones.gestor_simulacros import obtener_preguntas_simulacro
from interfaz.ventana_examen import VentanaExamen
from funciones.configuracion import NUM_TEMAS


class PantallaSimulacrosMixin:

    # Mostrar la pantalla de configuración de simulacros
    def mostrar_simulacros(self):

        # Limpiar el panel principal
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        # Título
        tk.Label(
            self.panel,
            text="Simulacros TAI",
            font=("Arial", 22, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        ).pack(anchor="w", padx=40, pady=(30, 10))

        # Descripción
        tk.Label(
            self.panel,
            text="Configura tu examen y practica para las oposiciones.",
            font=("Arial", 11),
            bg=self.color_fondo,
            fg="#64748B"
        ).pack(anchor="w", padx=40, pady=(0, 20))

        # Contenedor de configuración
        formulario = tk.Frame(
            self.panel,
            bg="white",
            padx=30,
            pady=25
        )

        formulario.pack(fill="x", padx=40, pady=10)

        # Modalidad
        tk.Label(
            formulario,
            text="Modalidad del simulacro:",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#1E293B"
        ).pack(anchor="w")

        self.modalidad_simulacro = ttk.Combobox(
            formulario,
            values=["Por tema", "Global"],
            state="readonly",
            width=30
        )

        self.modalidad_simulacro.pack(anchor="w", pady=(5, 15))
        self.modalidad_simulacro.set("Por tema")

        # Seleccionar tema
        self.etiqueta_tema_simulacro = tk.Label(
            formulario,
            text="Selecciona un tema:",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#1E293B"
        )

        self.etiqueta_tema_simulacro.pack(anchor="w")

        self.tema_simulacro = ttk.Combobox(
            formulario,
            values=[f"Tema {i}" for i in range(1, NUM_TEMAS + 1)],
            state="readonly",
            width=30
        )

        self.tema_simulacro.pack(anchor="w", pady=(5, 15))
        self.tema_simulacro.set("Tema 1")

        # Cantidad de preguntas
        tk.Label(
            formulario,
            text="Número de preguntas:",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#1E293B"
        ).pack(anchor="w")

        self.cantidad_simulacro = ttk.Combobox(
            formulario,
            values=["10", "20", "50", "100", "Todas"],
            state="readonly",
            width=30
        )

        self.cantidad_simulacro.pack(anchor="w", pady=(5, 20))
        self.cantidad_simulacro.set("10")

        # Detectar cambios de modalidad
        self.modalidad_simulacro.bind(
            "<<ComboboxSelected>>",
            self.cambiar_modalidad_simulacro
        )

        # Botón comenzar
        tk.Button(
            formulario,
            text="Comenzar simulacro",
            font=("Arial", 11, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=10,
            command=self.comenzar_simulacro
        ).pack(anchor="w")

    # Mostrar u ocultar el selector de tema
    def cambiar_modalidad_simulacro(self, evento=None):

        if self.modalidad_simulacro.get() == "Global":

            self.etiqueta_tema_simulacro.pack_forget()
            self.tema_simulacro.pack_forget()

        else:

            self.etiqueta_tema_simulacro.pack(anchor="w")
            self.tema_simulacro.pack(anchor="w", pady=(5, 15))

    # Preparar el simulacro
    def comenzar_simulacro(self):

        # Obtener la modalidad seleccionada
        modalidad = self.modalidad_simulacro.get()

        # Comprobar la modalidad
        if not modalidad:
            messagebox.showwarning(
                "Selecciona una modalidad",
                "Debes seleccionar una modalidad de simulacro."
            )
            return

        # Obtener el tema seleccionado
        if modalidad == "Por tema":

            if not self.tema_simulacro.get():
                messagebox.showwarning(
                    "Selecciona un tema",
                    "Debes seleccionar un tema."
                )
                return

            tema = int(
                self.tema_simulacro.get().replace("Tema ", "")
            )

        else:

            tema = None

        # Obtener la cantidad seleccionada
        cantidad_seleccionada = self.cantidad_simulacro.get()

        if cantidad_seleccionada == "Todas":

            cantidad = None

        else:

            cantidad = int(cantidad_seleccionada)

        # Obtener las preguntas del simulacro
        preguntas = obtener_preguntas_simulacro(
            tema=tema,
            cantidad=cantidad
        )

        # Comprobar si existen preguntas
        if not preguntas:

            messagebox.showwarning(
                "Sin preguntas",
                "No hay preguntas disponibles para esta modalidad."
            )
            return

        # Comprobar si hay menos preguntas de las solicitadas
        if cantidad is not None and len(preguntas) < cantidad:

            messagebox.showinfo(
                "Preguntas disponibles",
                f"Has solicitado {cantidad} preguntas, "
                f"pero solamente hay {len(preguntas)} disponibles."
            )

        # Nombre del simulacro para el historial
        if tema is None:
            descripcion = "Global"
        else:
            descripcion = f"Tema {tema}"

        # Abrir la pantalla del examen
        VentanaExamen(
            self.panel,
            preguntas,
            al_volver=self.mostrar_simulacros,
            descripcion=descripcion
        )
