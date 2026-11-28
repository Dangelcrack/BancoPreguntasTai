import tkinter as tk

from funciones.gestor_preguntas import cargar_preguntas


class PantallaInicioMixin:

    # Mostrar la pantalla de inicio
    def mostrar_inicio(self):

        # Limpiar el contenido anterior
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        # Título principal
        titulo = tk.Label(
            self.panel,
            text="Panel principal",
            font=("Arial", 24, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        )

        titulo.pack(anchor="w", padx=40, pady=(40, 10))

        # Recuperar las preguntas guardadas
        preguntas = cargar_preguntas()

        # Mostrar el número de preguntas
        tarjeta = tk.Frame(
            self.panel,
            bg="white",
            padx=30,
            pady=25
        )

        tarjeta.pack(anchor="w", padx=40, pady=20)

        tk.Label(
            tarjeta,
            text="Preguntas guardadas",
            font=("Arial", 12),
            bg="white",
            fg="#64748B"
        ).pack(anchor="w")

        tk.Label(
            tarjeta,
            text=str(len(preguntas)),
            font=("Arial", 32, "bold"),
            bg="white",
            fg="#2563EB"
        ).pack(anchor="w", pady=5)

        # Mensaje de bienvenida
        tk.Label(
            self.panel,
            text="Bienvenido a tu banco de preguntas para las oposiciones TAI.",
            font=("Arial", 12),
            bg=self.color_fondo,
            fg="#475569"
        ).pack(anchor="w", padx=40, pady=10)
