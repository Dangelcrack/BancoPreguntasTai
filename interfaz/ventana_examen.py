
import tkinter as tk
from tkinter import ttk, messagebox

from funciones.gestor_historial import calcular_resultado, guardar_intento


# Obtener el texto completo de una respuesta a partir de su letra
def texto_respuesta(pregunta, letra):

    if letra is None:
        return "Sin responder"

    return f"{letra}) {pregunta['respuestas'].get(letra, '')}"


class VentanaExamen:

    # al_volver: función que se ejecuta al pulsar "Volver a simulacros"
    # descripcion: nombre del simulacro para guardarlo en el historial
    def __init__(self, panel, preguntas, al_volver=None,
                 descripcion="Simulacro"):

        self.panel = panel
        self.preguntas = preguntas
        self.al_volver = al_volver
        self.descripcion = descripcion

        # Guardar las respuestas del usuario usando el índice de cada pregunta
        self.respuestas_usuario = {}

        self.indice_actual = 0

        # Limpiar el contenido anterior del panel
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        # Mostrar la primera pregunta
        self.mostrar_pregunta()

    # Mostrar la pregunta actual
    def mostrar_pregunta(self):

        # Limpiar la pantalla
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        pregunta = self.preguntas[self.indice_actual]

        # Título
        titulo = tk.Label(
            self.panel,
            text="Simulacro TAI",
            font=("Arial", 20, "bold")
        )
        titulo.pack(pady=15)

        # Número de pregunta
        contador = tk.Label(
            self.panel,
            text=f"Pregunta {self.indice_actual + 1} de {len(self.preguntas)}",
            font=("Arial", 12)
        )
        contador.pack(pady=10)

        # Enunciado
        enunciado = tk.Label(
            self.panel,
            text=pregunta["pregunta"],
            font=("Arial", 14, "bold"),
            wraplength=800,
            justify="left"
        )
        enunciado.pack(pady=20, padx=30, anchor="w")

        # Variable para guardar la opción seleccionada
        self.respuesta_actual = tk.StringVar(
            value=self.respuestas_usuario.get(self.indice_actual, "")
        )

        # Mostrar las cuatro respuestas
        for letra, texto in pregunta["respuestas"].items():

            opcion = tk.Radiobutton(
                self.panel,
                text=f"{letra}) {texto}",
                variable=self.respuesta_actual,
                value=letra,
                font=("Arial", 12),
                wraplength=800,
                justify="left",
                anchor="w",
                command=self.guardar_respuesta
            )

            opcion.pack(pady=8, padx=40, anchor="w")

        # Separación
        ttk.Separator(
            self.panel,
            orient="horizontal"
        ).pack(fill="x", padx=30, pady=25)

        # Botones de navegación
        botones = tk.Frame(self.panel)
        botones.pack(pady=15)

        anterior = tk.Button(
            botones,
            text="Anterior",
            command=self.pregunta_anterior,
            state="normal" if self.indice_actual > 0 else "disabled"
        )
        anterior.pack(side="left", padx=10)

        if self.indice_actual < len(self.preguntas) - 1:

            siguiente = tk.Button(
                botones,
                text="Siguiente",
                command=self.pregunta_siguiente
            )
            siguiente.pack(side="left", padx=10)

        else:

            finalizar = tk.Button(
                botones,
                text="Finalizar simulacro",
                command=self.finalizar_simulacro,
                bg="#2e7d32",
                fg="white"
            )
            finalizar.pack(side="left", padx=10)

    # Guardar la respuesta seleccionada
    def guardar_respuesta(self):

        respuesta = self.respuesta_actual.get()

        if respuesta:
            self.respuestas_usuario[self.indice_actual] = respuesta

    # Pasar a la pregunta siguiente
    def pregunta_siguiente(self):

        self.guardar_respuesta()

        if self.indice_actual < len(self.preguntas) - 1:
            self.indice_actual += 1
            self.mostrar_pregunta()

    # Volver a la pregunta anterior
    def pregunta_anterior(self):

        self.guardar_respuesta()

        if self.indice_actual > 0:
            self.indice_actual -= 1
            self.mostrar_pregunta()

    # Finalizar el examen
    def finalizar_simulacro(self):

        self.guardar_respuesta()

        # Contar las preguntas que se han dejado en blanco
        blancas = len(self.preguntas) - len(self.respuestas_usuario)

        mensaje = "¿Seguro que quieres finalizar el simulacro?"

        if blancas > 0:
            mensaje += f"\n\nTienes {blancas} preguntas sin responder."

        confirmar = messagebox.askyesno(
            "Finalizar simulacro",
            mensaje
        )

        if confirmar:
            self.mostrar_resultados()

    # Calcular y mostrar los resultados
    def mostrar_resultados(self):

        # Calcular aciertos, errores, preguntas en blanco y nota
        resultado = calcular_resultado(
            self.preguntas,
            self.respuestas_usuario
        )

        # Guardar el intento en el historial
        guardar_intento(self.descripcion, resultado)

        total = resultado["total"]
        aciertos = resultado["aciertos"]
        errores = resultado["errores"]
        blancas = resultado["blancas"]
        porcentaje = resultado["porcentaje"]

        # Limpiar la pantalla
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        # Título
        titulo = tk.Label(
            self.panel,
            text="Resultados del simulacro",
            font=("Arial", 20, "bold")
        )
        titulo.pack(pady=15)

        # Resumen
        resumen = tk.Label(
            self.panel,
            text=(
                f"Total de preguntas: {total}\n"
                f"Aciertos: {aciertos}\n"
                f"Errores: {errores}\n"
                f"En blanco: {blancas}\n\n"
                f"Porcentaje de aciertos: {porcentaje:.2f}%\n"
                f"Puntuación con penalización "
                f"(-{resultado['penalizacion']} por error): "
                f"{resultado['puntuacion']:.2f} de {total}\n"
                f"Nota sobre 10: {resultado['nota_sobre_10']:.2f}"
            ),
            font=("Arial", 13),
            justify="left"
        )
        resumen.pack(pady=15)

        ttk.Separator(
            self.panel,
            orient="horizontal"
        ).pack(fill="x", padx=20, pady=15)

        # Crear una zona con desplazamiento para revisar las preguntas
        contenedor = tk.Frame(self.panel)
        contenedor.pack(fill="both", expand=True, padx=20, pady=10)

        canvas = tk.Canvas(contenedor)
        barra = ttk.Scrollbar(
            contenedor,
            orient="vertical",
            command=canvas.yview
        )

        contenido = tk.Frame(canvas)

        contenido.bind(
            "<Configure>",
            lambda evento: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0, 0),
            window=contenido,
            anchor="nw"
        )

        canvas.configure(yscrollcommand=barra.set)

        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        # Revisar cada pregunta
        for indice, pregunta in enumerate(self.preguntas):

            respuesta_usuario = self.respuestas_usuario.get(indice)
            respuesta_correcta = pregunta["correcta"]

            if respuesta_usuario is None:
                estado = "EN BLANCO"

            elif respuesta_usuario == respuesta_correcta:
                estado = "CORRECTA"

            else:
                estado = "INCORRECTA"

            bloque = tk.LabelFrame(
                contenido,
                text=f"Pregunta {indice + 1} - {estado}",
                font=("Arial", 11, "bold"),
                padx=10,
                pady=10
            )
            bloque.pack(fill="x", pady=8)

            texto_pregunta = tk.Label(
                bloque,
                text=pregunta["pregunta"],
                font=("Arial", 11, "bold"),
                wraplength=750,
                justify="left"
            )
            texto_pregunta.pack(anchor="w", pady=5)

            tk.Label(
                bloque,
                text=(
                    "Tu respuesta: "
                    + texto_respuesta(pregunta, respuesta_usuario)
                ),
                font=("Arial", 10),
                wraplength=750,
                justify="left"
            ).pack(anchor="w", pady=3)

            tk.Label(
                bloque,
                text=(
                    "Respuesta correcta: "
                    + texto_respuesta(pregunta, respuesta_correcta)
                ),
                font=("Arial", 10, "bold"),
                fg="#2e7d32",
                wraplength=750,
                justify="left"
            ).pack(anchor="w", pady=3)

            # Mostrar la explicación si existe
            explicacion = pregunta.get("explicacion", "").strip()

            if explicacion:

                tk.Label(
                    bloque,
                    text=f"Explicación: {explicacion}",
                    font=("Arial", 10),
                    wraplength=750,
                    justify="left"
                ).pack(anchor="w", pady=5)

        # Botón para volver al inicio de simulacros
        boton_volver = tk.Button(
            self.panel,
            text="Volver a simulacros",
            command=self.volver_a_simulacros
        )
        boton_volver.pack(pady=15)

    # Volver a la pantalla de simulacros
    def volver_a_simulacros(self):

        # Si la ventana principal ha indicado a dónde volver, ir directamente
        if self.al_volver is not None:
            self.al_volver()
            return

        # Si no, limpiar la pantalla e indicar cómo iniciar otro simulacro
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        tk.Label(
            self.panel,
            text="Vuelve a seleccionar Simulacros en el menú.",
            font=("Arial", 13)
        ).pack(pady=40)
