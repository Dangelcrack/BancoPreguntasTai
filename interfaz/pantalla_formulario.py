import tkinter as tk
from tkinter import ttk, messagebox

from funciones.gestor_preguntas import (
    cargar_preguntas,
    anadir_pregunta,
    editar_pregunta
)
from funciones.configuracion import NUM_TEMAS


class PantallaFormularioMixin:

    # Mostrar el formulario para añadir o editar preguntas
    def mostrar_formulario(self, id_pregunta=None):

        # Buscar los datos de la pregunta si estamos editando
        pregunta_editar = None

        if id_pregunta is not None:

            preguntas = cargar_preguntas()

            for pregunta in preguntas:

                if pregunta["id"] == id_pregunta:
                    pregunta_editar = pregunta
                    break

            if pregunta_editar is None:
                messagebox.showerror(
                    "Error",
                    "No se ha encontrado la pregunta."
                )
                return

        # Limpiar el panel principal
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        # Título
        titulo = "Editar pregunta" if id_pregunta else "Añadir nueva pregunta"

        tk.Label(
            self.panel,
            text=titulo,
            font=("Arial", 22, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        ).pack(anchor="w", padx=40, pady=(25, 15))

        # Contenedor del formulario
        formulario = tk.Frame(
            self.panel,
            bg="white",
            padx=30,
            pady=20
        )

        formulario.pack(fill="both", expand=True, padx=40, pady=10)

        # Tema
        tk.Label(
            formulario,
            text="Tema:",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.entrada_tema = ttk.Combobox(
            formulario,
            values=[str(numero) for numero in range(1, NUM_TEMAS + 1)],
            state="readonly",
            width=10
        )

        self.entrada_tema.set("1")
        self.entrada_tema.pack(anchor="w", pady=(5, 15))

        # Enunciado
        tk.Label(
            formulario,
            text="Enunciado de la pregunta:",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.entrada_pregunta = tk.Text(
            formulario,
            height=3,
            font=("Arial", 11),
            wrap="word"
        )

        self.entrada_pregunta.pack(fill="x", pady=(5, 15))

        # Respuestas
        self.entradas_respuestas = {}

        tk.Label(
            formulario,
            text="Posibles respuestas:",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(0, 5))

        for letra in ["A", "B", "C", "D"]:

            fila = tk.Frame(formulario, bg="white")
            fila.pack(fill="x", pady=4)

            tk.Label(
                fila,
                text=letra + ")",
                font=("Arial", 11, "bold"),
                bg="white",
                width=3
            ).pack(side="left")

            entrada = tk.Entry(
                fila,
                font=("Arial", 11)
            )

            entrada.pack(side="left", fill="x", expand=True)

            self.entradas_respuestas[letra] = entrada

        # Respuesta correcta
        tk.Label(
            formulario,
            text="Respuesta correcta:",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(15, 5))

        self.respuesta_correcta = tk.StringVar(value="A")

        fila_correcta = tk.Frame(formulario, bg="white")
        fila_correcta.pack(anchor="w")

        for letra in ["A", "B", "C", "D"]:

            tk.Radiobutton(
                fila_correcta,
                text=letra,
                variable=self.respuesta_correcta,
                value=letra,
                bg="white",
                font=("Arial", 10)
            ).pack(side="left", padx=10)

        # Explicación
        tk.Label(
            formulario,
            text="Explicación (opcional):",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(15, 5))

        self.entrada_explicacion = tk.Text(
            formulario,
            height=3,
            font=("Arial", 10),
            wrap="word"
        )

        self.entrada_explicacion.pack(fill="x", pady=(0, 15))

        # Si estamos editando, rellenar los campos
        if pregunta_editar is not None:

            self.entrada_tema.set(str(pregunta_editar["tema"]))

            self.entrada_pregunta.insert(
                "1.0",
                pregunta_editar["pregunta"]
            )

            for letra, respuesta in pregunta_editar["respuestas"].items():
                self.entradas_respuestas[letra].insert(0, respuesta)

            self.respuesta_correcta.set(pregunta_editar["correcta"])

            self.entrada_explicacion.insert(
                "1.0",
                pregunta_editar.get("explicacion", "")
            )

        # Botones
        fila_botones = tk.Frame(formulario, bg="white")
        fila_botones.pack(anchor="e", pady=5)

        tk.Button(
            fila_botones,
            text="Limpiar",
            font=("Arial", 10),
            command=self.limpiar_formulario
        ).pack(side="left", padx=5)

        tk.Button(
            fila_botones,
            text="Guardar cambios" if id_pregunta else "Guardar pregunta",
            font=("Arial", 10, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=15,
            pady=8,
            command=lambda: self.guardar_formulario(id_pregunta)
        ).pack(side="left", padx=5)

    # Guardar los datos del formulario
    def guardar_formulario(self, id_pregunta=None):

        # Obtener el enunciado
        pregunta = self.entrada_pregunta.get("1.0", "end").strip()

        # Obtener las respuestas
        respuestas = {}

        for letra, entrada in self.entradas_respuestas.items():
            respuestas[letra] = entrada.get().strip()

        # Comprobar el enunciado
        if not pregunta:
            messagebox.showwarning(
                "Campo obligatorio",
                "Debes escribir el enunciado."
            )
            return

        # Comprobar las cuatro respuestas
        for letra, respuesta in respuestas.items():

            if not respuesta:
                messagebox.showwarning(
                    "Campo obligatorio",
                    "Debes completar la respuesta " + letra + "."
                )
                return

        # Crear el diccionario con los datos
        nuevos_datos = {
            "tema": int(self.entrada_tema.get()),
            "pregunta": pregunta,
            "respuestas": respuestas,
            "correcta": self.respuesta_correcta.get(),
            "explicacion": self.entrada_explicacion.get(
                "1.0", "end"
            ).strip()
        }

        # Comprobar si estamos añadiendo o editando
        if id_pregunta is None:

            anadir_pregunta(nuevos_datos)

            mensaje = "La pregunta se ha guardado correctamente."

        else:

            resultado = editar_pregunta(id_pregunta, nuevos_datos)

            if not resultado:
                messagebox.showerror(
                    "Error",
                    "No se ha podido editar la pregunta."
                )
                return

            mensaje = "Los cambios se han guardado correctamente."

        # Mostrar confirmación
        messagebox.showinfo("Guardado", mensaje)

        # Volver a la lista de preguntas si estamos editando
        if id_pregunta is not None:
            self.mostrar_preguntas()

        else:
            self.limpiar_formulario()

    # Limpiar todos los campos del formulario
    def limpiar_formulario(self):

        self.entrada_tema.set("1")

        self.entrada_pregunta.delete("1.0", "end")

        for entrada in self.entradas_respuestas.values():
            entrada.delete(0, "end")

        self.respuesta_correcta.set("A")

        self.entrada_explicacion.delete("1.0", "end")
