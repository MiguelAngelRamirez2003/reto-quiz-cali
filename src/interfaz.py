
"""Interfaz grafica con Tkinter. No calcula puntajes: le pregunta a Partida."""
import tkinter as tk
from tkinter import messagebox

from src.modelos import AliasInvalido, Partida
from src.almacenamiento import guardar_resultado, obtener_clasificacion, ErrorDatos


class App:
    def __init__(self, raiz, preguntas):
        self.raiz = raiz
        self.preguntas = preguntas
        self.partida = None
        self.ultimo_alias = ""
        self.resultado_registrado = False
        self.on_enter = lambda: None
        self.pantalla_anterior = self.mostrar_inicio

        raiz.title("Trivia Caleña")
        raiz.geometry("560x460")
        raiz.minsize(400, 380)
        # La tecla Enter ejecuta la accion principal de la pantalla actual
        raiz.bind("<Return>", lambda e: self.on_enter())
        self.mostrar_inicio()

    def limpiar(self):
        for w in self.raiz.winfo_children():
            w.destroy()

    # ---------------- INICIO ----------------
    def mostrar_inicio(self):
        self.limpiar()
        tk.Label(
            self.raiz,
            text="Trivia Caleña",
            font=("Arial", 22, "bold")
        ).pack(pady=(30, 5))

        tk.Label(
            self.raiz,
            text="¿Cuánto sabes de la cultura de Cali?",
            font=("Arial", 12)
        ).pack(pady=(0, 20))

        tk.Label(
            self.raiz,
            text="Alias (2 a 20 caracteres):",
            font=("Arial", 12)
        ).pack()

        self.entrada = tk.Entry(
            self.raiz,
            font=("Arial", 14),
            justify="center"
        )
        self.entrada.insert(0, self.ultimo_alias)
        self.entrada.pack(pady=5)
        self.entrada.focus()

        self.msg = tk.Label(
            self.raiz,
            text="",
            fg="red",
            font=("Arial", 11),
            wraplength=450
        )
        self.msg.pack()

        tk.Button(
            self.raiz,
            text="Iniciar partida",
            font=("Arial", 12),
            command=self.iniciar
        ).pack(pady=10)

        # Permite consultar la clasificación desde el inicio
        tk.Button(
            self.raiz,
            text="Ver clasificación",
            font=("Arial", 12),
            command=lambda: self.mostrar_clasificacion(self.mostrar_inicio)
        ).pack(pady=5)

        self.on_enter = self.iniciar

    def iniciar(self):
        try:
            self.partida = Partida(self.entrada.get(), self.preguntas)
        except AliasInvalido as error:
            self.msg.config(text=str(error))
            self.entrada.focus()
            return

        self.ultimo_alias = self.partida.alias
        self.resultado_registrado = False
        self.mostrar_pregunta()

    # ---------------- JUEGO ----------------
    def mostrar_pregunta(self):
        self.limpiar()
        p = self.partida.pregunta_actual

        tk.Label(
            self.raiz,
            text=f"Pregunta {self.partida.numero_actual} de {self.partida.total}",
            font=("Arial", 11, "bold")
        ).pack(pady=(15, 5))

        tk.Label(
            self.raiz,
            text=p.enunciado,
            font=("Arial", 14),
            wraplength=480,
            justify="left"
        ).pack(pady=10, padx=20)

        self.eleccion = tk.IntVar(value=-1)
        self.radios = []

        for i, opcion in enumerate(p.opciones):
            r = tk.Radiobutton(
                self.raiz,
                text=opcion,
                variable=self.eleccion,
                value=i,
                font=("Arial", 12),
                anchor="w",
                wraplength=450,
                justify="left"
            )
            r.pack(fill="x", padx=40, pady=2)
            self.radios.append(r)

        self.radios[0].focus()

        self.resultado = tk.Label(
            self.raiz,
            text="",
            font=("Arial", 12, "bold"),
            wraplength=480
        )
        self.resultado.pack(pady=8)

        self.btn_confirmar = tk.Button(
            self.raiz,
            text="Confirmar",
            font=("Arial", 12),
            command=self.confirmar
        )
        self.btn_confirmar.pack(pady=3)

        texto_sig = "Ver resultado" if self.partida.es_ultima() else "Siguiente"

        self.btn_siguiente = tk.Button(
            self.raiz,
            text=texto_sig,
            font=("Arial", 12),
            command=self.siguiente,
            state="disabled"
        )
        self.btn_siguiente.pack(pady=3)

        self.on_enter = self.accion_enter_juego

    def accion_enter_juego(self):
        if self.partida.ya_respondida():
            self.siguiente()
        else:
            self.confirmar()

    def confirmar(self):
        if self.partida.ya_respondida():
            return

        if self.eleccion.get() == -1:
            self.resultado.config(
                text="Selecciona una opción antes de confirmar.",
                fg="red"
            )
            return

        acierto = self.partida.responder(self.eleccion.get())
        self.btn_confirmar.config(state="disabled")

        for r in self.radios:
            r.config(state="disabled")

        if acierto:
            self.resultado.config(
                text="¡Correcto! +10 puntos",
                fg="green"
            )
        else:
            correcta = self.partida.pregunta_actual.texto_correcto
            self.resultado.config(
                text=f"Incorrecto. La respuesta correcta era: {correcta}",
                fg="red"
            )

        self.btn_siguiente.config(state="normal")
        self.btn_siguiente.focus()

    def siguiente(self):
        if not self.partida.ya_respondida():
            return

        self.partida.siguiente()

        if self.partida.terminada:
            self.mostrar_final()
        else:
            self.mostrar_pregunta()

    # ---------------- FINAL ----------------
    def mostrar_final(self):
        self.limpiar()
        p = self.partida

        # Guardar el resultado de la partida una sola vez
        if not self.resultado_registrado:
            try:
                guardar_resultado({
                    "alias": p.alias,
                    "aciertos": p.aciertos,
                    "errores": p.errores,
                    "puntaje": p.puntaje
                })
                mensaje_guardado = "Resultado guardado correctamente."

            except ErrorDatos as error:
                mensaje_guardado = f"No se pudo guardar el resultado: {error}"

            self.resultado_registrado = True
        else:
            mensaje_guardado = "Resultado de la partida."

        tk.Label(
            self.raiz,
            text="¡Partida terminada!",
            font=("Arial", 20, "bold")
        ).pack(pady=(30, 10))

        tk.Label(
            self.raiz,
            text=f"Jugador: {p.alias}",
            font=("Arial", 13)
        ).pack()

        tk.Label(
            self.raiz,
            text=f"Aciertos: {p.aciertos}",
            font=("Arial", 14)
        ).pack(pady=2)

        tk.Label(
            self.raiz,
            text=f"Errores: {p.errores}",
            font=("Arial", 14)
        ).pack(pady=2)

        tk.Label(
            self.raiz,
            text=f"Puntaje: {p.puntaje} / 100",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        tk.Label(
            self.raiz,
            text=mensaje_guardado,
            font=("Arial", 10),
            wraplength=450
        ).pack(pady=5)

        tk.Button(
            self.raiz,
            text="Ver clasificación",
            font=("Arial", 12),
            command=lambda: self.mostrar_clasificacion(self.mostrar_final)
        ).pack(pady=5)

        btn = tk.Button(
            self.raiz,
            text="Jugar de nuevo",
            font=("Arial", 12),
            command=self.mostrar_inicio
        )
        btn.pack(pady=5)
        btn.focus()

        self.on_enter = self.mostrar_inicio

    # ---------------- CLASIFICACION ----------------
    def mostrar_clasificacion(self, pantalla_anterior=None):
        self.limpiar()

        # Guarda la pantalla desde la que se abrió la clasificación
        self.pantalla_anterior = pantalla_anterior or self.mostrar_inicio

        tk.Label(
            self.raiz,
            text="TOP 5 - CLASIFICACIÓN",
            font=("Arial", 20, "bold")
        ).pack(pady=(25, 15))

        try:
            clasificacion = obtener_clasificacion()

            if not clasificacion:
                tk.Label(
                    self.raiz,
                    text="Todavía no hay partidas registradas.",
                    font=("Arial", 12)
                ).pack(pady=20)

            else:
                for posicion, registro in enumerate(clasificacion, start=1):
                    texto = (
                        f"{posicion}. {registro['alias']}  |  "
                        f"{registro['puntaje']} puntos"
                    )

                    tk.Label(
                        self.raiz,
                        text=texto,
                        font=("Arial", 13, "bold"),
                        anchor="w"
                    ).pack(fill="x", padx=40, pady=5)

        except ErrorDatos as error:
            tk.Label(
                self.raiz,
                text=f"No se pudo cargar la clasificación: {error}",
                fg="red",
                font=("Arial", 11),
                wraplength=450
            ).pack(pady=15)

        tk.Button(
            self.raiz,
            text="Volver",
            font=("Arial", 12),
            command=self.pantalla_anterior
        ).pack(pady=10)

        tk.Button(
            self.raiz,
            text="Jugar de nuevo",
            font=("Arial", 12),
            command=self.mostrar_inicio
        ).pack(pady=5)

        # Enter también permite regresar a la pantalla anterior
        self.on_enter = self.pantalla_anterior


def mostrar_error(titulo, mensaje):
    messagebox.showerror(titulo, mensaje)
