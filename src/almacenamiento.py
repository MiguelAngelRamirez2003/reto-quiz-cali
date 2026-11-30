"""Carga y guardado de datos."""
import json
import os

from src.modelos import Pregunta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_PREGUNTAS = os.path.join(RAIZ, "data", "preguntas.json")


class ErrorDatos(Exception):
    """No se pudo leer o interpretar un archivo de datos (mensaje apto para el usuario)."""


def cargar_preguntas(ruta=RUTA_PREGUNTAS):
    """Devuelve la lista de Pregunta o lanza ErrorDatos con un mensaje claro."""
    try:
        with open(ruta, encoding="utf-8") as archivo:
            registros = json.load(archivo)
        preguntas = [Pregunta.desde_dict(r) for r in registros]
    except FileNotFoundError:
        raise ErrorDatos(f"No se encontró el banco de preguntas: {ruta}")
    except OSError as error:
        raise ErrorDatos(f"No se pudo leer el banco de preguntas: {error}")
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise ErrorDatos(f"El banco de preguntas no es válido: {error}")
    if not preguntas:
        raise ErrorDatos("El banco de preguntas está vacío.")
    return preguntas


# Dias 8 y 9: aqui se agregaran guardar_resultado() y cargar_historial().
