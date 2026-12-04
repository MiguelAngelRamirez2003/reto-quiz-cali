"""Logica del juego: Pregunta y Partida. No usa interfaz grafica ni archivos."""
from dataclasses import dataclass
import random

NUM_PREGUNTAS = 10
OPCIONES_POR_PREGUNTA = 4
PUNTOS_POR_ACIERTO = 10
ALIAS_MIN = 2
ALIAS_MAX = 20


class AliasInvalido(ValueError):
    """El alias no cumple las reglas; su mensaje se puede mostrar al usuario."""


def validar_alias(texto):
    """Quita espacios en los extremos y devuelve el alias limpio.

    Lanza AliasInvalido con un mensaje claro si queda vacio o si su
    longitud no esta entre ALIAS_MIN y ALIAS_MAX caracteres."""
    alias = (texto or "").strip()
    if not alias:
        raise AliasInvalido("Escribe un alias: no puede estar vacío ni ser solo espacios.")
    if len(alias) < ALIAS_MIN:
        raise AliasInvalido(f"El alias debe tener al menos {ALIAS_MIN} caracteres.")
    if len(alias) > ALIAS_MAX:
        raise AliasInvalido(f"El alias puede tener máximo {ALIAS_MAX} caracteres.")
    return alias


@dataclass(frozen=True)
class Pregunta:
    """Datos de una pregunta y el comportamiento de comprobar una opcion."""
    id: int
    enunciado: str
    opciones: tuple
    correcta: int  # posicion (0 a 3) de la opcion correcta

    def __post_init__(self):
        if not self.enunciado.strip():
            raise ValueError(f"La pregunta {self.id} no tiene enunciado.")
        if len(self.opciones) != OPCIONES_POR_PREGUNTA:
            raise ValueError(
                f"La pregunta {self.id} debe tener {OPCIONES_POR_PREGUNTA} opciones.")
        if not 0 <= self.correcta < len(self.opciones):
            raise ValueError(f"La pregunta {self.id} tiene una posición correcta inválida.")

    def es_correcta(self, indice_opcion):
        return indice_opcion == self.correcta

    @property
    def texto_correcto(self):
        return self.opciones[self.correcta]

    @classmethod
    def desde_dict(cls, datos):
        """Crea una Pregunta a partir de un registro del JSON."""
        return cls(
            id=datos["id"],
            enunciado=datos["enunciado"],
            opciones=tuple(datos["opciones"]),
            correcta=datos["correcta"],
        )


class Partida:
    """Controla el avance, evalua cada respuesta una sola vez y calcula el puntaje."""

    def __init__(self, alias, preguntas, cantidad=NUM_PREGUNTAS):
        self.alias = validar_alias(alias)
        if len(preguntas) < cantidad:
            raise ValueError(f"Se necesitan al menos {cantidad} preguntas.")
        self.preguntas = random.sample(preguntas, cantidad) #orden aleatorio
        self._respuestas = {}  # id de pregunta -> True/False (acerto)
        self._indice = 0       # posicion de la pregunta actual

    # ---- consulta del estado (todo se calcula a partir de las respuestas) ----
    @property
    def total(self):
        return len(self.preguntas)

    @property
    def numero_actual(self):
        """Numero para mostrar 'Pregunta 3 de 10'."""
        return min(self._indice + 1, self.total)

    @property
    def terminada(self):
        return self._indice >= self.total

    @property
    def pregunta_actual(self):
        return None if self.terminada else self.preguntas[self._indice]

    @property
    def aciertos(self):
        return sum(1 for acerto in self._respuestas.values() if acerto)

    @property
    def errores(self):
        return len(self._respuestas) - self.aciertos

    @property
    def puntaje(self):
        return self.aciertos * PUNTOS_POR_ACIERTO

    @property
    def puntaje_maximo(self):
        return self.total * PUNTOS_POR_ACIERTO

    def ya_respondida(self):
        pregunta = self.pregunta_actual
        return pregunta is not None and pregunta.id in self._respuestas

    def es_ultima(self):
        return self._indice == self.total - 1

    # ---- acciones ----
    def responder(self, indice_opcion):
        """Confirma la opcion para la pregunta actual y dice si acerto.

        Si la pregunta ya fue respondida no se evalua de nuevo: se devuelve
        el resultado original y el puntaje no cambia."""
        if self.terminada:
            raise RuntimeError("La partida ya terminó.")
        pregunta = self.pregunta_actual
        if pregunta.id in self._respuestas:
            return self._respuestas[pregunta.id]
        if not isinstance(indice_opcion, int) or not 0 <= indice_opcion < len(pregunta.opciones):
            raise ValueError("Selecciona una de las opciones disponibles.")
        acerto = pregunta.es_correcta(indice_opcion)
        self._respuestas[pregunta.id] = acerto
        return acerto

    def siguiente(self):
        """Pasa a la siguiente pregunta, solo si la actual ya se confirmo."""
        if self.terminada:
            return
        if not self.ya_respondida():
            raise RuntimeError("Confirma una respuesta antes de continuar.")
        self._indice += 1

    def resumen(self):
        """Resultado de la partida, calculado a partir de las respuestas."""
        return {
            "alias": self.alias,
            "aciertos": self.aciertos,
            "errores": self.errores,
            "puntaje": self.puntaje,
        }
