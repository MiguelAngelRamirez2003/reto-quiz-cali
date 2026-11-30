"""Carga y guardado de datos."""
import json
import os
import tempfile

from src.modelos import Pregunta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_PREGUNTAS = os.path.join(RAIZ, "data", "preguntas.json")
RUTA_RESULTADOS = os.path.join(RAIZ, "data", "resultados.json")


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


def cargar_historial(ruta=RUTA_RESULTADOS):
    """Carga el historial de partidas guardadas.

    Si el archivo no existe, devuelve una lista vacía.
    Si ocurre un error de lectura o los datos no son válidos,
    lanza ErrorDatos.
    """
    try:
        with open(ruta, encoding="utf-8") as archivo:
            historial = json.load(archivo)

    except FileNotFoundError:
        return []

    except OSError as error:
        raise ErrorDatos(
            f"No se pudo leer el historial de partidas: {error}"
        )

    except json.JSONDecodeError as error:
        raise ErrorDatos(
            f"El historial de partidas no contiene JSON válido: {error}"
        )

    if not isinstance(historial, list):
        raise ErrorDatos("El historial debe contener una lista de partidas.")

    campos_requeridos = {
        "consecutivo",
        "alias",
        "aciertos",
        "errores",
        "puntaje"
    }

    for registro in historial:
        if not isinstance(registro, dict):
            raise ErrorDatos("El historial contiene un registro inválido.")

        if not campos_requeridos.issubset(registro.keys()):
            raise ErrorDatos(
                "Un registro del historial no contiene todos los campos requeridos."
            )

    return historial

def guardar_resultado(resultado, ruta=RUTA_RESULTADOS):
    """Guarda una partida terminada y le asigna un consecutivo."""

    campos_requeridos = {
        "alias",
        "aciertos",
        "errores",
        "puntaje"
    }

    if not isinstance(resultado, dict):
        raise ErrorDatos("El resultado de la partida no es válido.")

    if not campos_requeridos.issubset(resultado.keys()):
        raise ErrorDatos("El resultado no contiene todos los campos requeridos.")

    alias = resultado["alias"]

    if not isinstance(alias, str) or not alias.strip():
        raise ErrorDatos("El alias del resultado no es válido.")

    aciertos = resultado["aciertos"]
    errores = resultado["errores"]
    puntaje = resultado["puntaje"]

    if type(aciertos) is not int or type(errores) is not int:
        raise ErrorDatos("Los aciertos y errores deben ser números enteros.")

    if type(puntaje) is not int:
        raise ErrorDatos("El puntaje debe ser un número entero.")

    if aciertos < 0 or errores < 0:
        raise ErrorDatos("Los aciertos y errores no pueden ser negativos.")

    if aciertos + errores != 10:
        raise ErrorDatos("La partida debe contener 10 respuestas.")

    if puntaje != aciertos * 10:
        raise ErrorDatos("El puntaje no corresponde a los aciertos.")

    # Recuperar el historial existente.
    historial = cargar_historial(ruta)

    # Determinar el siguiente consecutivo.
    siguiente_consecutivo = max(
        (registro["consecutivo"] for registro in historial),
        default=0
    ) + 1

    # Construir el nuevo registro.
    nuevo_registro = {
        "consecutivo": siguiente_consecutivo,
        "alias": alias.strip(),
        "aciertos": aciertos,
        "errores": errores,
        "puntaje": puntaje
    }

    # Agregarlo sin eliminar las partidas anteriores.
    historial.append(nuevo_registro)

    # Crear la carpeta de datos si no existe.
    carpeta = os.path.dirname(os.path.abspath(ruta))
    os.makedirs(carpeta, exist_ok=True)

    archivo_temporal = None

    try:
        # Crear archivo temporal en la misma carpeta.
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=carpeta,
            delete=False
        ) as archivo:
            json.dump(
                historial,
                archivo,
                ensure_ascii=False,
                indent=4
            )
            archivo_temporal = archivo.name

        # Reemplazar el historial solo cuando la escritura terminó.
        os.replace(archivo_temporal, ruta)

    except OSError as error:
        raise ErrorDatos(
            f"No se pudo guardar el resultado de la partida: {error}"
        )

    finally:
        # Si quedó un temporal, intentar eliminarlo.
        if archivo_temporal and os.path.exists(archivo_temporal):
            try:
                os.remove(archivo_temporal)
            except OSError:
                pass

    return nuevo_registro

def obtener_clasificacion(historial=None):
    """Devuelve las cinco mejores partidas ordenadas por puntaje.

    En caso de empate, aparece primero la partida con menor consecutivo.
    """
    if historial is None:
        historial = cargar_historial()

    resultados_ordenados = sorted(
        historial,
        key=lambda registro: (
            -registro["puntaje"],
            registro["consecutivo"]
        )
    )

    return resultados_ordenados[:5]