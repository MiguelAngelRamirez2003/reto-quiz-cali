# Trivia Caleña

Proyecto final de Lenguajes de Programación (Reto Quiz). Aplicación de escritorio en
Python y Tkinter: una trivia de 10 preguntas sobre la **cultura de Cali**, con puntaje,
historial de partidas y clasificación de las cinco mejores.

## Integrantes y aportes

| Integrante | Aporte |
|---|---|
| Miguel Angel Ramirez Villani | _Integración y organización del proyecto. Unificación de la estructura del código en src/, eliminación de archivos y estructuras duplicadas, revisión del funcionamiento general de la aplicación, verificación de la lógica de almacenamiento del historial y clasificación TOP 5, ejecución y validación de pruebas unitarias y manuales (P1–P7), comprobación del manejo de errores de lectura y escritura de archivos JSON, documentación de resultados y organización de las evidencias de pruebas en el README. Implementación de 10 preguntas aleatorias sin repetición a partir del banco de 25 preguntas disponibles. Cada nueva partida puede presentar una combinación diferente de preguntas, revision final del README._ |
| Luisa Fernanda Zuñiga Campo | Diseño del boceto de las cuatro pantallas de la interfaz. Desarrollo de la primera versión de la lógica del juego (clases Pregunta y Partida, validación del alias, cálculo de aciertos, errores y puntaje) con su ejecución por consola y sus pruebas unitarias, cuyas validaciones se integraron en src/modelos.py. Revisión general del proyecto del día 7 con lista de hallazgos (docs/revision_dia7.md). Limpieza del repositorio: eliminación de desktop.ini, ajuste del .gitignore y reubicación del boceto en docs/. Prueba de la entrega final desde una carpeta limpia para confirmar que la aplicación y las pruebas unitarias arrancan con las instrucciones del README. |
| Jose David Celorio Angulo | Mejoramiento de la interfaz gráfica con Tkinter. Incorporación del botón «Ver clasificación» en la pantalla de inicio para consultar el TOP 5 sin necesidad de iniciar una partida. Implementación del botón «Volver» en la pantalla de clasificación para regresar a la pantalla desde la que se ingresó, ya sea el inicio o el resultado de la partida. Ajuste de la navegación mediante la tecla Enter para mantener el comportamiento correspondiente a cada pantalla |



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

Resultado más reciente: _Ran 16 tests in 0.003s

OK_.

## Ubicación de los datos

- `data/preguntas.json`: banco de 25 preguntas. Cada partida usa 10, en orden aleatorio.
- `data/resultados.json`: almacena el historial de partidas finalizadas, incluyendo los resultados de los jugadores. Se utiliza para recuperar los resultados y generar la clasificación de las cinco mejores partidas.

## Estructura del proyecto

```
main.py                  punto de entrada
src/
  modelos.py             lógica: Pregunta, Partida y validación del alias
  almacenamiento.py      lectura (y guardado) de archivos JSON
  interfaz.py            ventana Tkinter (no calcula puntajes)
data/preguntas.json
tests/test_partida.py    pruebas unitarias
evidencias
README
```

## Pruebas manuales (P1 a P7)

Las pruebas manuales se realizaron con el objetivo de verificar el funcionamiento de la aplicación, la validación de entradas, el cálculo de puntajes, la persistencia de los resultados y el manejo de errores relacionados con el historial.

| ID | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|
| P1 | Un alias vacío o compuesto por espacios no permite iniciar la partida y solicita un alias válido. | La aplicación rechazó el alias inválido y solicitó ingresar uno válido. | Aprobado |
| P2 | No permite avanzar sin seleccionar una respuesta. La confirmación de una respuesta no puede generar puntos repetidos. | Se verificó que es necesario seleccionar una opción para continuar y que una respuesta confirmada no puede puntuarse nuevamente. | Aprobado |
| P3 | Una partida con 7 respuestas correctas y 3 incorrectas obtiene 70 puntos y genera un único registro. | Se verificó el resultado de 70 puntos y su registro en el historial. | Aprobado |
| P4 | Una nueva partida con todas las respuestas incorrectas obtiene 0 puntos, sin eliminar la partida anterior. | Se comprobó la partida con 0 puntos y la conservación de los registros anteriores. | Aprobado |
| P5 | El TOP 5 muestra los cinco mejores puntajes en orden descendente, respetando el orden de registro en caso de empate. | Se verificó la clasificación, el orden de los puntajes, el desempate por consecutivo y la limitación a cinco resultados. | Aprobado |
| P6 | La aplicación inicia sin un historial previo y guarda correctamente la primera partida. | Se verificó el funcionamiento sin historial previo y la generación del primer registro. | Aprobado |
| P7 | Los errores de lectura o escritura se informan claramente y no provocan la pérdida o sobrescritura del historial. | Se probaron un JSON corrupto y un fallo de escritura. La aplicación informó los errores y se verificó la conservación del historial original. | Aprobado |

### Evidencias de las pruebas

#### P1 — Validación del alias

![P1 - Alias inválido](evidencias/P1.png)

#### P2 — Validación de respuestas

![P2 - No permite avanzar sin selección](evidencias/P2.png)

#### P3 — Cálculo y registro del puntaje

![P3 - Resultado de 70 puntos](evidencias/P3.png)

#### P4 — Reinicio de la partida

![P4 - Resultado de 0 puntos](evidencias/P4.png)

![P4 - Historial conservado](evidencias/P4_2.png)

#### P5 — Clasificación TOP 5

![P5 - Clasificación TOP 5](evidencias/P5_2.png)

![P5 - Consecutivos](evidencias/P5.png)

#### P6 — Historial inexistente

![P6 - Primer registro](evidencias/P6.png)

#### P7 — Manejo de errores y protección del historial

![P7 - Error de JSON corrupto](evidencias/P7_2.png)

![P7 - Error de escritura](evidencias/P7.png)

## Paradigma y estructuras utilizadas

- **Programación orientada a objetos:** `Pregunta` (datos más el comportamiento de comprobar una
  opción) y `Partida` (controla el avance, evalúa cada respuesta y calcula el puntaje). El estado
  interno de `Partida` está encapsulado y solo se modifica con `responder()` y `siguiente()`.
- **Programación dirigida por eventos:** la interfaz Tkinter reacciona a botones y a la tecla Enter.
- **Separación de responsabilidades:** la lógica (`modelos.py`) no conoce la interfaz ni los
  archivos; la interfaz solo le pregunta a `Partida`; `almacenamiento.py` se encarga del JSON.
- **Estructuras de datos:**
  - lista de `Pregunta` (el orden es aleatorio)
  - diccionario `id de pregunta -> acertó` dentro de `Partida`: garantiza que cada pregunta se
    evalúa una sola vez, y de él se calculan aciertos, errores y puntaje;
  - JSON para persistir datos legibles y fáciles de revisar.
