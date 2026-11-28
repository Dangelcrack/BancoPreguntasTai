import tkinter as tk
from tkinter import messagebox

from funciones.comparador_preguntas import buscar_preguntas_similares
from funciones.gestor_preguntas import cargar_preguntas, eliminar_pregunta
from funciones.gestor_revisiones import cargar_revisiones, guardar_revision


class PantallaSimilaresMixin:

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

                    # Pedir confirmación antes de eliminar, porque no se puede deshacer
                    def confirmar_eliminacion(id_eliminar, id_conservar):

                        return messagebox.askyesno(
                            "Confirmar eliminación",
                            f"Se eliminará definitivamente la pregunta "
                            f"{id_eliminar} y se conservará la "
                            f"{id_conservar}.\n\n"
                            "Esta acción no se puede deshacer.\n"
                            "¿Quieres continuar?",
                            parent=ventana
                        )

                    # Conservar la primera pregunta y eliminar la segunda
                    def conservar_primera():

                        if not confirmar_eliminacion(id2, id1):
                            return

                        # Al eliminar la pregunta también se borran sus revisiones
                        eliminar_pregunta(id2)

                        ventana.destroy()
                        self.mostrar_similares()

                    # Conservar la segunda pregunta y eliminar la primera
                    def conservar_segunda():

                        if not confirmar_eliminacion(id1, id2):
                            return

                        eliminar_pregunta(id1)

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
