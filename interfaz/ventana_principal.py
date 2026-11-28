
import tkinter as tk
from tkinter import ttk, messagebox

from funciones.gestor_simulacros import obtener_preguntas_simulacro
from interfaz.ventana_examen import VentanaExamen
from funciones.gestor_preguntas import (
    cargar_preguntas,
    anadir_pregunta,
    editar_pregunta,
    eliminar_pregunta
)

from funciones.comparador_preguntas import buscar_preguntas_similares

from funciones.gestor_revisiones import (
    cargar_revisiones,
    guardar_revision
)


class VentanaPrincipal:

    def __init__(self, ventana):

        # Configuración de la ventana
        self.ventana = ventana
        self.ventana.title("Banco de Preguntas TAI")
        self.ventana.geometry("1100x700")
        self.ventana.minsize(900, 600)

        # Colores de la aplicación
        self.color_menu = "#1E293B"
        self.color_fondo = "#F1F5F9"
        self.color_texto = "#FFFFFF"

        # Crear los elementos de la interfaz
        self.crear_menu()
        self.crear_panel_principal()

    # Crear el menú lateral
    def crear_menu(self):

        self.menu = tk.Frame(
            self.ventana,
            bg=self.color_menu,
            width=230
        )

        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)

        # Título del menú
        titulo = tk.Label(
            self.menu,
            text="BANCO TAI",
            font=("Arial", 19, "bold"),
            bg=self.color_menu,
            fg=self.color_texto
        )

        titulo.pack(pady=30)

        # Botones del menú
        opciones = [
            "Inicio",
            "Añadir pregunta",
            "Gestionar preguntas",
            "Temas",
            "Preguntas similares",
            "Simulacros",
            "Estadísticas"
        ]

        for opcion in opciones:

            boton = tk.Button(
                self.menu,
                text=opcion,
                font=("Arial", 11),
                bg=self.color_menu,
                fg=self.color_texto,
                activebackground="#334155",
                activeforeground=self.color_texto,
                relief="flat",
                anchor="w",
                padx=20,
                pady=12,
                command=lambda texto=opcion: self.seleccionar_opcion(texto)
            )

            boton.pack(fill="x")

    # Crear el panel principal
    def crear_panel_principal(self):

        self.panel = tk.Frame(
            self.ventana,
            bg=self.color_fondo
        )

        self.panel.pack(side="right", fill="both", expand=True)

        self.mostrar_inicio()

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

    # Gestionar las opciones del menú
    def seleccionar_opcion(self, opcion):

        if opcion == "Inicio":
            self.mostrar_inicio()

        elif opcion == "Añadir pregunta":
            self.mostrar_formulario()

        elif opcion == "Gestionar preguntas":
            self.mostrar_preguntas()

        elif opcion == "Preguntas similares":
            self.mostrar_similares()

        elif opcion == "Simulacros":
            self.mostrar_simulacros()

        else:
            print("Has seleccionado:", opcion)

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
            values=[f"Tema {i}" for i in range(1, 35)],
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

        # Abrir la pantalla del examen
        VentanaExamen(self.panel, preguntas)
        # Mostrar la pantalla de preguntas similares
    def mostrar_similares(self):

        # Limpiar el panel principal
        for elemento in self.panel.winfo_children():
            elemento.destroy()

        # Título
        tk.Label(
            self.panel,
            text="Preguntas similares",
            font=("Arial", 22, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        ).pack(anchor="w", padx=40, pady=20)

        # Descripción
        tk.Label(
            self.panel,
            text="Aquí podrás localizar y clasificar preguntas que se parecen entre sí.",
            font=("Arial", 11),
            bg=self.color_fondo,
            fg="#64748B"
        ).pack(anchor="w", padx=40)

        # Obtener las preguntas
        preguntas = cargar_preguntas()

        # Buscar parejas similares
        similares = buscar_preguntas_similares(preguntas)

        # Obtener las revisiones guardadas
        revisiones = cargar_revisiones()

        # Contenedor principal
        contenido = tk.Frame(
            self.panel,
            bg=self.color_fondo
        )

        contenido.pack(fill="both", expand=True, padx=40, pady=10)

        # Mostrar el número de parejas encontradas
        tk.Label(
            contenido,
            text=f"Parejas encontradas: {len(similares)}",
            font=("Arial", 14, "bold"),
            bg=self.color_fondo,
            fg="#1E293B"
        ).pack(anchor="w", pady=10)

        # Comprobar si existen parejas similares
        if not similares:

            tk.Label(
                contenido,
                text="No se han encontrado preguntas similares.",
                font=("Arial", 12),
                bg=self.color_fondo,
                fg="#64748B"
            ).pack(pady=30)

            return

        # Recorrer las parejas encontradas
        for pareja in similares:

            id1 = pareja["id1"]
            id2 = pareja["id2"]

            # Comprobar si la pareja ya está revisada
            estado_actual = "Pendiente"

            for revision in revisiones:

                if (
                    revision["id1"] == min(id1, id2)
                    and revision["id2"] == max(id1, id2)
                ):
                    estado_actual = revision["estado"]
                    break

            # Tarjeta de la pareja
            tarjeta = tk.Frame(
                contenido,
                bg="white",
                padx=20,
                pady=15
            )

            tarjeta.pack(fill="x", pady=10)

            # Porcentaje de similitud
            tk.Label(
                tarjeta,
                text=f"Similitud: {pareja['similitud']}%",
                font=("Arial", 11, "bold"),
                bg="white",
                fg="#2563EB"
            ).pack(anchor="w")

            # Primera pregunta
            tk.Label(
                tarjeta,
                text=f"Pregunta {id1}: {pareja['pregunta1']}",
                font=("Arial", 11),
                bg="white",
                fg="#1E293B",
                wraplength=800,
                justify="left"
            ).pack(anchor="w", pady=8)

            # Segunda pregunta
            tk.Label(
                tarjeta,
                text=f"Pregunta {id2}: {pareja['pregunta2']}",
                font=("Arial", 11),
                bg="white",
                fg="#1E293B",
                wraplength=800,
                justify="left"
            ).pack(anchor="w", pady=8)

            # Mostrar estado actual
            etiqueta_estado = tk.Label(
                tarjeta,
                text=f"Clasificación: {estado_actual}",
                font=("Arial", 10, "bold"),
                bg="white",
                fg="#64748B"
            )

            etiqueta_estado.pack(anchor="w", pady=5)

            # Función para guardar la clasificación
            def clasificar(estado, id1=id1, id2=id2, etiqueta=etiqueta_estado):

                # Si son duplicadas, preguntar cuál queremos conservar
                if estado == "Duplicadas":

                    # Crear una ventana para elegir la pregunta
                    ventana = tk.Toplevel(self.ventana)
                    ventana.title("Seleccionar pregunta")
                    ventana.geometry("600x300")
                    ventana.transient(self.ventana)
                    ventana.grab_set()

                    # Recuperar los datos de las dos preguntas
                    preguntas = cargar_preguntas()

                    pregunta1 = next(p for p in preguntas if p["id"] == id1)
                    pregunta2 = next(p for p in preguntas if p["id"] == id2)

                    tk.Label(
                        ventana,
                        text="¿Qué pregunta quieres conservar?",
                        font=("Arial", 12, "bold")
                    ).pack(pady=10)

                    # Mostrar la primera pregunta
                    tk.Label(
                        ventana,
                        text=f"Pregunta 1:\n{pregunta1['pregunta']}",
                        wraplength=550,
                        justify="left"
                    ).pack(pady=10)

                    # Mostrar la segunda pregunta
                    tk.Label(
                        ventana,
                        text=f"Pregunta 2:\n{pregunta2['pregunta']}",
                        wraplength=550,
                        justify="left"
                    ).pack(pady=10)

                    # Conservar la primera pregunta y eliminar la segunda
                    def conservar_primera():

                        eliminar_pregunta(id2)
                        guardar_revision(id1, id2, estado)

                        ventana.destroy()
                        self.mostrar_similares()

                    # Conservar la segunda pregunta y eliminar la primera
                    def conservar_segunda():

                        eliminar_pregunta(id1)
                        guardar_revision(id1, id2, estado)

                        ventana.destroy()
                        self.mostrar_similares()

                    tk.Button(
                        ventana,
                        text="Conservar pregunta 1",
                        command=conservar_primera
                    ).pack(pady=5)

                    tk.Button(
                        ventana,
                        text="Conservar pregunta 2",
                        command=conservar_segunda
                    ).pack(pady=5)

                else:

                    # Para relacionadas y diferentes, guardar solamente la clasificación
                    guardar_revision(id1, id2, estado)
                    etiqueta.config(text=f"Clasificación: {estado}")

            # Contenedor de botones
            botones = tk.Frame(
                tarjeta,
                bg="white"
            )

            botones.pack(anchor="w", pady=10)

            # Botón duplicadas
            tk.Button(
                botones,
                text="Duplicadas",
                command=lambda i=id1, j=id2: clasificar("Duplicadas", i, j),
                bg="#2563EB",
                fg="white",
                relief="flat",
                padx=10,
                pady=5
            ).pack(side="left", padx=5)

            # Botón relacionadas
            tk.Button(
                botones,
                text="Relacionadas",
                command=lambda i=id1, j=id2: clasificar("Relacionadas", i, j),
                bg="#D97706",
                fg="white",
                relief="flat",
                padx=10,
                pady=5
            ).pack(side="left", padx=5)

            # Botón diferentes
            tk.Button(
                botones,
                text="Diferentes",
                command=lambda i=id1, j=id2: clasificar("Diferentes", i, j),
                bg="#64748B",
                fg="white",
                relief="flat",
                padx=10,
                pady=5
            ).pack(side="left", padx=5)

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
            values=[str(numero) for numero in range(1, 35)],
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

    # Editar la pregunta seleccionada en la tabla
    def editar_seleccionada(self):

        id_pregunta = self.obtener_seleccionada()

        if id_pregunta is None:
            return

        # Abrir el formulario con los datos existentes
        self.mostrar_formulario(id_pregunta)

    # Limpiar todos los campos del formulario
    def limpiar_formulario(self):

        self.entrada_tema.set("1")

        self.entrada_pregunta.delete("1.0", "end")

        for entrada in self.entradas_respuestas.values():
            entrada.delete(0, "end")

        self.respuesta_correcta.set("A")

        self.entrada_explicacion.delete("1.0", "end")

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
            values=["Todos"] + [str(i) for i in range(1, 35)],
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

        texto = self.busqueda.get().lower().strip()
        tema = self.filtro_tema.get()

        preguntas_filtradas = []

        for pregunta in preguntas:

            coincide_texto = (
                texto in pregunta["pregunta"].lower()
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
