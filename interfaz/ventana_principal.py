import tkinter as tk

from interfaz.pantalla_inicio import PantallaInicioMixin
from interfaz.pantalla_simulacros import PantallaSimulacrosMixin
from interfaz.pantalla_similares import PantallaSimilaresMixin
from interfaz.pantalla_formulario import PantallaFormularioMixin
from interfaz.pantalla_preguntas import PantallaPreguntasMixin
from interfaz.pantalla_estadisticas import PantallaEstadisticasMixin
from interfaz.pantalla_temas import PantallaTemasMixin


class VentanaPrincipal(
    PantallaInicioMixin,
    PantallaSimulacrosMixin,
    PantallaSimilaresMixin,
    PantallaFormularioMixin,
    PantallaPreguntasMixin,
    PantallaEstadisticasMixin,
    PantallaTemasMixin
):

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

    # Gestionar las opciones del menú
    def seleccionar_opcion(self, opcion):

        if opcion == "Inicio":
            self.mostrar_inicio()

        elif opcion == "Añadir pregunta":
            self.mostrar_formulario()

        elif opcion == "Gestionar preguntas":
            self.mostrar_preguntas()

        elif opcion == "Temas":
            self.mostrar_temas()

        elif opcion == "Preguntas similares":
            self.mostrar_similares()

        elif opcion == "Simulacros":
            self.mostrar_simulacros()

        elif opcion == "Estadísticas":
            self.mostrar_estadisticas()

        else:
            print("Has seleccionado:", opcion)
