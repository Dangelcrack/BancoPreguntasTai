import tkinter as tk
from tkinter import ttk

from funciones.gestor_historial import cargar_historial, estadisticas_por_tema


class PantallaEstadisticasMixin:

    # Mostrar el historial de simulacros y el rendimiento por tema
    def mostrar_estadisticas(self):

        # Limpiar el panel principal
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        # Título
        tk.Label(
            self.panel,
            text="Estadísticas",
            font=("Arial", 22, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        ).pack(anchor="w", padx=40, pady=(30, 10))

        historial = cargar_historial()

        # Comprobar si hay simulacros realizados
        if not historial:

            tk.Label(
                self.panel,
                text="Todavía no has realizado ningún simulacro.",
                font=("Arial", 12),
                bg=self.color_fondo,
                fg="#64748B"
            ).pack(anchor="w", padx=40, pady=20)

            return

        # Resumen general
        media = sum(i["porcentaje"] for i in historial) / len(historial)
        mejor = max(i["nota_sobre_10"] for i in historial)

        resumen = tk.Frame(self.panel, bg=self.color_fondo)
        resumen.pack(anchor="w", padx=40, pady=10)

        datos_resumen = [
            ("Simulacros realizados", str(len(historial))),
            ("Media de aciertos", f"{media:.1f}%"),
            ("Mejor nota (sobre 10)", f"{mejor:.2f}")
        ]

        for etiqueta, valor in datos_resumen:

            tarjeta = tk.Frame(resumen, bg="white", padx=25, pady=15)
            tarjeta.pack(side="left", padx=(0, 15))

            tk.Label(
                tarjeta,
                text=etiqueta,
                font=("Arial", 10),
                bg="white",
                fg="#64748B"
            ).pack(anchor="w")

            tk.Label(
                tarjeta,
                text=valor,
                font=("Arial", 22, "bold"),
                bg="white",
                fg="#2563EB"
            ).pack(anchor="w")

        # Rendimiento por tema
        tk.Label(
            self.panel,
            text="Rendimiento por tema",
            font=("Arial", 13, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        ).pack(anchor="w", padx=40, pady=(20, 5))

        tabla_temas = ttk.Treeview(
            self.panel,
            columns=("tema", "respondidas", "aciertos", "porcentaje"),
            show="headings",
            height=6
        )

        for columna, titulo, ancho in [
            ("tema", "Tema", 80),
            ("respondidas", "Respondidas", 110),
            ("aciertos", "Aciertos", 100),
            ("porcentaje", "% de aciertos", 120)
        ]:
            tabla_temas.heading(columna, text=titulo)
            tabla_temas.column(columna, width=ancho, anchor="center")

        for tema, datos in estadisticas_por_tema(historial).items():

            porcentaje = datos["aciertos"] / datos["respondidas"] * 100

            tabla_temas.insert(
                "",
                "end",
                values=(
                    tema,
                    datos["respondidas"],
                    datos["aciertos"],
                    f"{porcentaje:.1f}%"
                )
            )

        tabla_temas.pack(anchor="w", padx=40)

        # Últimos simulacros
        tk.Label(
            self.panel,
            text="Últimos simulacros",
            font=("Arial", 13, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        ).pack(anchor="w", padx=40, pady=(20, 5))

        tabla_intentos = ttk.Treeview(
            self.panel,
            columns=(
                "fecha", "simulacro", "aciertos",
                "errores", "blancas", "nota"
            ),
            show="headings",
            height=8
        )

        for columna, titulo, ancho in [
            ("fecha", "Fecha", 140),
            ("simulacro", "Simulacro", 110),
            ("aciertos", "Aciertos", 80),
            ("errores", "Errores", 80),
            ("blancas", "En blanco", 80),
            ("nota", "Nota /10", 80)
        ]:
            tabla_intentos.heading(columna, text=titulo)
            tabla_intentos.column(columna, width=ancho, anchor="center")

        # Mostrar primero los más recientes
        for intento in reversed(historial[-30:]):

            tabla_intentos.insert(
                "",
                "end",
                values=(
                    intento["fecha"],
                    intento["simulacro"],
                    intento["aciertos"],
                    intento["errores"],
                    intento["blancas"],
                    f"{intento['nota_sobre_10']:.2f}"
                )
            )

        tabla_intentos.pack(anchor="w", padx=40, pady=(0, 20))
