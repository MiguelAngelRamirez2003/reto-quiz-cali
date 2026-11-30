# Trivia Caleña

Proyecto final de Lenguajes de Programación (Reto Quiz). Aplicación de escritorio en
Python y Tkinter: una trivia de 10 preguntas sobre la **cultura de Cali**, con puntaje,
historial de partidas y clasificación de las cinco mejores.

## Integrantes y aportes

| Integrante | Aporte |
|---|---|
| Miguel Angel Ramirez Villani | _Integración y organización del proyecto. Unificación de la estructura del código en src/, actualización de archivos del proyecto, eliminación de la versión duplicada trivia_calena/, revisión del funcionamiento de la aplicación y ejecución de pruebas unitarias para verificar la lógica del juego._ |
| Luisa Fernanda Zuñiga Campo | _completar_ |
| Jose David Celorio Angulo | _completar_ |

Si algo se programó entre varios, indíquenlo aquí con los nombres de quienes participaron.

## Tema y lenguaje

- **Tema:** cultura de Cali (historia, música, gastronomía, lugares, deporte y literatura).
- **Lenguaje:** Python 3.8 o superior.
- **Interfaz:** Tkinter (viene incluido con Python en Windows; no hay que instalar nada más).
- **Datos:** archivos JSON.

## Instalación y ejecución

1. Instalar Python desde python.org (en el instalador, marcar "Add Python to PATH").
2. Descomprimir el proyecto y abrir una terminal dentro de la carpeta `reto-quiz-cali`.
3. Ejecutar:

```
python main.py
```

No se necesitan librerías externas.

## Cómo ejecutar las pruebas unitarias

Desde la misma carpeta, sin abrir ninguna ventana:

```
python -m unittest discover -v
```

Incluye U1, U2 y U3 (`PruebasObligatorias`) y otras pruebas de la lógica (0, 70 y 100 puntos,
alias inválidos, opción fuera de rango, carga del banco de preguntas).

Resultado más reciente: _pegar aquí la última línea de la salida (por ejemplo `Ran 15 tests ... OK`)_.

## Ubicación de los datos

- `data/preguntas.json`: banco de 25 preguntas. Cada partida usa las primeras 10, en orden fijo.
- `data/resultados.json`: historial de partidas _(se agrega en los días 8 y 9; actualizar esta línea al terminar)_.

## Estructura del proyecto

```
main.py                  punto de entrada
src/
  modelos.py             lógica: Pregunta, Partida y validación del alias
  almacenamiento.py      lectura (y guardado) de archivos JSON
  interfaz.py            ventana Tkinter (no calcula puntajes)
data/preguntas.json
tests/test_partida.py    pruebas unitarias
```

## Pruebas manuales (P1 a P7)

| ID | Resultado esperado | Resultado obtenido | ¿Coincide? |
|---|---|---|---|
| P1 | Alias vacío o con espacios: no inicia y pide un alias válido | _pendiente_ | |
| P2 | No avanza sin seleccionar; varios clics en Confirmar suman solo 10 | _pendiente_ | |
| P3 | 7 aciertos, 3 errores, 70 puntos; se guarda un solo registro | _pendiente_ | |
| P4 | Jugar de nuevo con todo incorrecto: 0 puntos y se conserva la partida anterior | _pendiente_ | |
| P5 | Con 50, 90, 90, 20, 80 y 100: aparecen 100, 90, 90, 80 y 50 (empate: primero el registrado antes) | _pendiente_ | |
| P6 | En una copia sin historial: abre sin error y guarda la primera partida | _pendiente_ | |
| P7 | Fallo de lectura o guardado: mensaje claro, sin sobrescribir el historial | _pendiente_ | |

## Paradigma y estructuras utilizadas

- **Programación orientada a objetos:** `Pregunta` (datos más el comportamiento de comprobar una
  opción) y `Partida` (controla el avance, evalúa cada respuesta y calcula el puntaje). El estado
  interno de `Partida` está encapsulado y solo se modifica con `responder()` y `siguiente()`.
- **Programación dirigida por eventos:** la interfaz Tkinter reacciona a botones y a la tecla Enter.
- **Separación de responsabilidades:** la lógica (`modelos.py`) no conoce la interfaz ni los
  archivos; la interfaz solo le pregunta a `Partida`; `almacenamiento.py` se encarga del JSON.
- **Estructuras de datos:**
  - lista de `Pregunta` (el orden es fijo y se recorre por posición);
  - tupla para las opciones de cada pregunta (no deben cambiar);
  - diccionario `id de pregunta -> acertó` dentro de `Partida`: garantiza que cada pregunta se
    evalúa una sola vez, y de él se calculan aciertos, errores y puntaje;
  - JSON para persistir datos legibles y fáciles de revisar.
