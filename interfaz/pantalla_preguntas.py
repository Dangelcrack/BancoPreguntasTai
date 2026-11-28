import tkinter as tk
from tkinter import ttk, messagebox

from funciones.comparador_preguntas import normalizar_texto
from funciones.gestor_preguntas import cargar_preguntas, eliminar_pregunta
from funciones.configuracion import NUM_TEMAS


class PantallaPreguntasMixin:

    # Mostrar todas las preguntas guardadas
    def mostrar_preguntas(self):

        # Limpiar el panel principal
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        # Título
        tk.Label(
            self.panel,
            text="Gestionar preguntas",
            font=("Arial", 22, "bold"),
            bg=self.color_fondo
        ).pack(anchor="w", padx=40, pady=20)

        # Zona de búsqueda
        zona_busqueda = tk.Frame(self.panel, bg=self.color_fondo)
        zona_busqueda.pack(fill="x", padx=40, pady=10)

        tk.Label(
            zona_busqueda,
            text="Buscar:",
            bg=self.color_fondo
        ).pack(side="left")

        self.busqueda = tk.Entry(
            zona_busqueda,
            font=("Arial", 11),
            width=30
        )

        self.busqueda.pack(side="left", padx=10)

        tk.Label(
            zona_busqueda,
            text="Tema:",
            bg=self.color_fondo
        ).pack(side="left", padx=(15, 5))

        self.filtro_tema = ttk.Combobox(
            zona_busqueda,
            values=["Todos"] + [str(i) for i in range(1, NUM_TEMAS + 1)],
            state="readonly",
            width=8
        )

        self.filtro_tema.set("Todos")
        self.filtro_tema.pack(side="left")

        tk.Button(
            zona_busqueda,
            text="Buscar",
            command=self.filtrar_preguntas
        ).pack(side="left", padx=10)

        # Crear tabla
        columnas = ("id", "tema", "pregunta", "correcta")

        self.tabla = ttk.Treeview(
            self.panel,
            columns=columnas,
            show="headings"
        )

        self.tabla.heading("id", text="ID")
        self.tabla.heading("tema", text="Tema")
        self.tabla.heading("pregunta", text="Pregunta")
        self.tabla.heading("correcta", text="Correcta")

        self.tabla.column("id", width=50)
        self.tabla.column("tema", width=70)
        self.tabla.column("pregunta", width=500)
        self.tabla.column("correcta", width=100)

        self.tabla.pack(fill="both", expand=True, padx=40, pady=10)

        # Botones de gestión
        botones = tk.Frame(self.panel, bg=self.color_fondo)
        botones.pack(anchor="e", padx=40, pady=15)

        tk.Button(
            botones,
            text="Ver pregunta",
            command=self.ver_pregunta
        ).pack(side="left", padx=5)

        tk.Button(
            botones,
            text="Editar",
            command=self.editar_seleccionada
        ).pack(side="left", padx=5)

        tk.Button(
            botones,
            text="Eliminar",
            command=self.eliminar_seleccionada
        ).pack(side="left", padx=5)

        # Mostrar las preguntas
        self.filtrar_preguntas()

    # Cargar las preguntas en la tabla
    def cargar_tabla(self, preguntas):

        # Eliminar los registros anteriores
        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        # Introducir las preguntas
        for pregunta in preguntas:

            self.tabla.insert(
                "",
                "end",
                values=(
                    pregunta["id"],
                    pregunta["tema"],
                    pregunta["pregunta"],
                    pregunta["correcta"]
                )
            )

    # Buscar y filtrar preguntas
    def filtrar_preguntas(self):

        preguntas = cargar_preguntas()

        # Se compara sin tildes, mayúsculas ni signos de puntuación
        texto = normalizar_texto(self.busqueda.get())
        tema = self.filtro_tema.get()

        preguntas_filtradas = []

        for pregunta in preguntas:

            coincide_texto = (
                texto in normalizar_texto(pregunta["pregunta"])
            )

            coincide_tema = (
                tema == "Todos"
                or str(pregunta["tema"]) == tema
            )

            if coincide_texto and coincide_tema:
                preguntas_filtradas.append(pregunta)

        self.cargar_tabla(preguntas_filtradas)

    # Obtener la pregunta seleccionada
    def obtener_seleccionada(self):

        seleccion = self.tabla.selection()

        if not seleccion:
            messagebox.showwarning(
                "Selecciona una pregunta",
                "Debes seleccionar una pregunta de la tabla."
            )
            return None

        valores = self.tabla.item(seleccion[0], "values")

        return int(valores[0])

    # Editar la pregunta seleccionada en la tabla
    def editar_seleccionada(self):

        id_pregunta = self.obtener_seleccionada()

        if id_pregunta is None:
            return

        # Abrir el formulario con los datos existentes
        self.mostrar_formulario(id_pregunta)

    # Consultar una pregunta
    def ver_pregunta(self):

        id_pregunta = self.obtener_seleccionada()

        if id_pregunta is None:
            return

        preguntas = cargar_preguntas()

        for pregunta in preguntas:

            if pregunta["id"] == id_pregunta:

                texto = (
                    f"Tema: {pregunta['tema']}\n\n"
                    f"{pregunta['pregunta']}\n\n"
                )

                for letra, respuesta in pregunta["respuestas"].items():
                    texto += f"{letra}) {respuesta}\n"

                texto += (
                    f"\nRespuesta correcta: {pregunta['correcta']}\n"
                    f"\nExplicación: {pregunta.get('explicacion', '')}"
                )

                messagebox.showinfo("Detalle de la pregunta", texto)

                return

    # Eliminar una pregunta
    def eliminar_seleccionada(self):

        id_pregunta = self.obtener_seleccionada()

        if id_pregunta is None:
            return

        confirmar = messagebox.askyesno(
            "Eliminar pregunta",
            "¿Seguro que quieres eliminar esta pregunta?"
        )

        if confirmar:

            eliminar_pregunta(id_pregunta)

            self.filtrar_preguntas()

            messagebox.showinfo(
                "Pregunta eliminada",
                "La pregunta se ha eliminado correctamente."
            )
