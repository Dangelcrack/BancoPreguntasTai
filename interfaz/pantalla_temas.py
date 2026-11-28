import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from funciones.gestor_simulacros import obtener_preguntas_simulacro
from funciones.gestor_temas import (
    resumen_temas,
    guardar_nombre,
    LONGITUD_MAXIMA_NOMBRE
)
from interfaz.ventana_examen import VentanaExamen


class PantallaTemasMixin:

    # Mostrar la lista de temas con sus preguntas y su rendimiento
    def mostrar_temas(self, tema_seleccionado=None):

        # Limpiar el panel principal
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        resumen = resumen_temas()

        # Título
        tk.Label(
            self.panel,
            text="Temas",
            font=("Arial", 22, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        ).pack(anchor="w", padx=40, pady=(30, 5))

        # Descripción con el estado del banco
        con_preguntas = sum(1 for t in resumen if t["preguntas"] > 0)
        total_preguntas = sum(t["preguntas"] for t in resumen)

        tk.Label(
            self.panel,
            text=(
                f"{con_preguntas} de {len(resumen)} temas con preguntas · "
                f"{total_preguntas} preguntas en total"
            ),
            font=("Arial", 11),
            bg=self.color_fondo,
            fg="#64748B"
        ).pack(anchor="w", padx=40, pady=(0, 15))

        # Botones de acción (se colocan abajo antes que la tabla para que
        # siempre se vean aunque la ventana sea pequeña)
        botones = tk.Frame(self.panel, bg=self.color_fondo)
        botones.pack(side="bottom", anchor="e", padx=40, pady=15)

        for texto, accion in [
            ("Ver preguntas", self.ver_preguntas_del_tema),
            ("Añadir pregunta", self.anadir_pregunta_al_tema),
            ("Renombrar tema", self.renombrar_tema),
            ("Practicar tema", self.practicar_tema)
        ]:
            tk.Button(
                botones,
                text=texto,
                command=accion
            ).pack(side="left", padx=5)

        # Tabla de temas con barra de desplazamiento
        contenedor = tk.Frame(self.panel, bg=self.color_fondo)
        contenedor.pack(fill="both", expand=True, padx=40, pady=(0, 5))

        self.tabla_temas = ttk.Treeview(
            contenedor,
            columns=("tema", "nombre", "preguntas", "acierto"),
            show="headings",
            selectmode="browse"
        )

        for columna, titulo, ancho, alineacion in [
            ("tema", "Tema", 70, "center"),
            ("nombre", "Nombre", 380, "w"),
            ("preguntas", "Preguntas", 100, "center"),
            ("acierto", "% de acierto", 110, "center")
        ]:
            self.tabla_temas.heading(columna, text=titulo)
            self.tabla_temas.column(
                columna,
                width=ancho,
                anchor=alineacion,
                stretch=(columna == "nombre")
            )

        barra = ttk.Scrollbar(
            contenedor,
            orient="vertical",
            command=self.tabla_temas.yview
        )

        self.tabla_temas.configure(yscrollcommand=barra.set)

        self.tabla_temas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        # Los temas sin preguntas se muestran en gris
        self.tabla_temas.tag_configure("vacio", foreground="#94A3B8")

        for datos in resumen:

            if datos["porcentaje"] is None:
                acierto = "—"
            else:
                acierto = f"{datos['porcentaje']:.1f}%"

            self.tabla_temas.insert(
                "",
                "end",
                iid=str(datos["tema"]),
                values=(
                    datos["tema"],
                    datos["nombre"] or "(sin nombre)",
                    datos["preguntas"],
                    acierto
                ),
                tags=("vacio",) if datos["preguntas"] == 0 else ()
            )

        # Con doble clic se abren las preguntas del tema
        self.tabla_temas.bind(
            "<Double-1>",
            lambda evento: self.ver_preguntas_del_tema()
        )

        # Mantener seleccionado el tema con el que se estaba trabajando
        if tema_seleccionado is not None:

            iid = str(tema_seleccionado)

            if self.tabla_temas.exists(iid):
                self.tabla_temas.selection_set(iid)
                self.tabla_temas.focus(iid)
                self.tabla_temas.see(iid)

    # Obtener el número del tema seleccionado en la tabla
    def obtener_tema_seleccionado(self):

        seleccion = self.tabla_temas.selection()

        if not seleccion:
            messagebox.showwarning(
                "Selecciona un tema",
                "Debes seleccionar un tema de la tabla."
            )
            return None

        return int(seleccion[0])

    # Abrir la gestión de preguntas filtrada por el tema seleccionado
    def ver_preguntas_del_tema(self):

        tema = self.obtener_tema_seleccionado()

        if tema is None:
            return

        self.mostrar_preguntas()
        self.filtro_tema.set(str(tema))
        self.filtrar_preguntas()

    # Abrir el formulario de nueva pregunta con el tema ya elegido
    def anadir_pregunta_al_tema(self):

        tema = self.obtener_tema_seleccionado()

        if tema is None:
            return

        self.mostrar_formulario()
        self.entrada_tema.set(str(tema))

    # Cambiar el nombre del tema seleccionado
    def renombrar_tema(self):

        tema = self.obtener_tema_seleccionado()

        if tema is None:
            return

        nombre_actual = self.tabla_temas.item(str(tema), "values")[1]

        if nombre_actual == "(sin nombre)":
            nombre_actual = ""

        nombre = simpledialog.askstring(
            "Renombrar tema",
            f"Nombre del tema {tema}:\n"
            "(déjalo vacío para quitar el nombre)",
            initialvalue=nombre_actual,
            parent=self.ventana
        )

        # Si se cancela el cuadro, no se cambia nada
        if nombre is None:
            return

        if len(" ".join(nombre.split())) > LONGITUD_MAXIMA_NOMBRE:
            messagebox.showwarning(
                "Nombre demasiado largo",
                f"El nombre puede tener como máximo "
                f"{LONGITUD_MAXIMA_NOMBRE} caracteres."
            )
            return

        guardar_nombre(tema, nombre)

        self.mostrar_temas(tema_seleccionado=tema)

    # Empezar un simulacro con todas las preguntas del tema seleccionado
    def practicar_tema(self):

        tema = self.obtener_tema_seleccionado()

        if tema is None:
            return

        preguntas = obtener_preguntas_simulacro(tema=tema)

        if not preguntas:
            messagebox.showwarning(
                "Sin preguntas",
                f"El tema {tema} todavía no tiene preguntas."
            )
            return

        VentanaExamen(
            self.panel,
            preguntas,
            al_volver=lambda: self.mostrar_temas(tema_seleccionado=tema),
            descripcion=f"Tema {tema}"
        )
