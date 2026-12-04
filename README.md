# Trivia Caleña

Proyecto final de Lenguajes de Programación (Reto Quiz). Aplicación de
escritorio desarrollada en Python y Tkinter: una trivia de 10 preguntas
sobre la **cultura de Cali**, con puntaje, historial de partidas y
clasificación de las cinco mejores.

## Integrantes y aportes

  -----------------------------------------------------------------------
  Integrante                          Aporte
  ----------------------------------- -----------------------------------
  Miguel Angel Ramirez Villani        Integración y organización del
                                      proyecto. Unificación de la
                                      estructura del código en `src/`,
                                      eliminación de archivos y
                                      estructuras duplicadas, revisión
                                      del funcionamiento general de la
                                      aplicación, verificación de la
                                      lógica de almacenamiento del
                                      historial y clasificación TOP 5,
                                      ejecución y validación de pruebas
                                      unitarias y manuales (P1--P7),
                                      comprobación del manejo de errores
                                      de lectura y escritura de archivos
                                      JSON, documentación de resultados y
                                      organización de las evidencias de
                                      pruebas en el README.

  Luisa Fernanda Zuñiga Campo         Diseño del boceto de las cuatro
                                      pantallas de la interfaz.
                                      Desarrollo de la primera versión de
                                      la lógica del juego (clases
                                      `Pregunta` y `Partida`, validación
                                      del alias, cálculo de aciertos,
                                      errores y puntaje) con su ejecución
                                      por consola y sus pruebas
                                      unitarias, cuyas validaciones se
                                      integraron en `src/modelos.py`.
                                      Revisión general del proyecto del
                                      día 7 con lista de hallazgos
                                      (`docs/revision_dia7.md`). Limpieza
                                      del repositorio: eliminación de
                                      `desktop.ini`, ajuste del
                                      `.gitignore` y reubicación del
                                      boceto en `docs/`. Prueba de la
                                      entrega final desde una carpeta
                                      limpia para confirmar que la
                                      aplicación y las pruebas unitarias
                                      arrancan con las instrucciones del
                                      README.

  Jose David Celorio Angulo           Mejoramiento de la interfaz gráfica
                                      con Tkinter. Incorporación del
                                      botón «Ver clasificación» en la
                                      pantalla de inicio para consultar
                                      el TOP 5 sin necesidad de iniciar
                                      una partida. Implementación del
                                      botón «Volver» en la pantalla de
                                      clasificación para regresar a la
                                      pantalla desde la que se ingresó,
                                      ya sea el inicio o el resultado de
                                      la partida. Ajuste de la navegación
                                      mediante la tecla Enter para
                                      mantener el comportamiento
                                      correspondiente a cada pantalla.
  -----------------------------------------------------------------------

## Tema y lenguaje

-   **Tema:** cultura de Cali (historia, música, gastronomía, lugares,
    deporte y literatura).
-   **Lenguaje:** Python 3.8 o superior.
-   **Interfaz:** Tkinter (incluido con Python en Windows).
-   **Datos:** archivos JSON.

## Funcionalidades principales

-   Inicio de partida mediante un alias de entre 2 y 20 caracteres.
-   Validación de alias vacíos o compuestos únicamente por espacios.
-   Banco de 25 preguntas sobre la cultura de Cali.
-   Selección aleatoria de 10 preguntas por partida, sin repetir
    preguntas dentro de una misma partida.
-   Cuatro opciones de respuesta por pregunta y una única respuesta
    correcta.
-   Validación para impedir avanzar sin seleccionar una respuesta.
-   Evaluación de cada pregunta una sola vez.
-   Asignación de 10 puntos por respuesta correcta y 0 puntos por
    respuesta incorrecta.
-   Presentación del resultado final con aciertos, errores y puntaje
    sobre 100.
-   Almacenamiento automático de una única entrada por partida
    terminada.
-   Conservación del historial al cerrar y volver a abrir la aplicación.
-   Clasificación TOP 5 ordenada por puntaje descendente.
-   Desempate mediante el número consecutivo de registro: aparece
    primero el resultado registrado antes.
-   Posibilidad de consultar la clasificación desde la pantalla de
    inicio.
-   Opción de volver a jugar sin eliminar los resultados anteriores.

## Instalación y ejecución

### Requisitos

-   Python 3.8 o superior.
-   Tkinter disponible en la instalación de Python.

No se necesitan librerías externas.

### Descargar el proyecto

Clonar el repositorio:

``` bash
git clone URL_DEL_REPOSITORIO
```

Ingresar a la carpeta del proyecto:

``` bash
cd reto-quiz-cali
```

### Ejecutar la aplicación

Desde la carpeta principal, ejecutar:

``` bash
python main.py
```

## Cómo ejecutar las pruebas unitarias

Desde la misma carpeta del proyecto, ejecutar:

``` bash
python -m unittest discover -v
```

Las pruebas se ejecutan automáticamente sin necesidad de abrir la
interfaz gráfica.

Incluyen las tres comprobaciones obligatorias:

-   **U1:** una respuesta correcta aumenta los aciertos en uno y suma 10
    puntos.
-   **U2:** una respuesta incorrecta no aumenta los aciertos ni el
    puntaje.
-   **U3:** registrar dos veces la misma respuesta correcta mantiene un
    solo acierto y 10 puntos.

También se incluyen pruebas adicionales para verificar resultados de 0,
70 y 100 puntos, alias inválidos, opciones fuera de rango, carga del
banco de preguntas y selección de preguntas aleatorias sin repetir
dentro de una partida.

## Ubicación de los datos

Los datos se encuentran en la carpeta `data/`:

-   `data/preguntas.json`: banco de 25 preguntas. Cada partida
    selecciona aleatoriamente 10 preguntas diferentes, sin repetirlas
    durante esa partida.
-   `data/resultados.json`: historial persistente de las partidas
    terminadas. Conserva los resultados anteriores y permite continuar
    la numeración consecutiva.

Si el archivo del historial no existe, la aplicación puede iniciar con
un historial vacío y guardar el primer resultado al terminar una
partida.

Si ocurre un error durante la lectura o escritura, la aplicación informa
el problema y evita sobrescribir el historial existente con información
vacía.

## Estructura del proyecto

``` text
reto-quiz-cali/
│
├── main.py
│
├── src/
│   ├── __init__.py
│   ├── modelos.py
│   ├── almacenamiento.py
│   └── interfaz.py
│
├── data/
│   ├── preguntas.json
│   └── resultados.json
│
├── tests/
│   ├── __init__.py
│   └── test_partida.py
│
├── docs/
│
├── evidencias/
│
├── .gitignore
└── README.md
```

### Descripción de los módulos

-   `main.py`: punto de entrada de la aplicación.
-   `src/modelos.py`: contiene la lógica del juego, las clases
    `Pregunta` y `Partida`, la validación de respuestas y el cálculo del
    puntaje.
-   `src/almacenamiento.py`: administra la lectura, escritura y
    recuperación del historial de resultados, además de la clasificación
    TOP 5.
-   `src/interfaz.py`: contiene la interfaz gráfica desarrollada con
    Tkinter y la navegación entre pantallas.
-   `data/preguntas.json`: contiene el banco de preguntas.
-   `data/resultados.json`: conserva los resultados de las partidas.
-   `tests/test_partida.py`: contiene las pruebas unitarias.
-   `docs/`: contiene documentación complementaria del proyecto.
-   `evidencias/`: contiene las capturas de pantalla de las pruebas
    manuales.

## Pruebas manuales (P1 a P7)

Las pruebas manuales se realizaron con el objetivo de verificar el
funcionamiento de la aplicación, la validación de entradas, el cálculo
de puntajes, la persistencia de los resultados y el manejo de errores
relacionados con el historial.

  -----------------------------------------------------------------------
  ID                Resultado         Resultado         Estado
                    esperado          obtenido          
  ----------------- ----------------- ----------------- -----------------
  P1                Un alias vacío o  La aplicación     Aprobado
                    compuesto por     rechazó el alias  
                    espacios no       inválido y        
                    permite iniciar   solicitó ingresar 
                    la partida y      uno válido.       
                    solicita un alias                   
                    válido.                             

  P2                No permite        Se verificó que   Aprobado
                    avanzar sin       es necesario      
                    seleccionar una   seleccionar una   
                    respuesta. La     opción para       
                    confirmación de   continuar y que   
                    una respuesta no  una respuesta     
                    puede generar     confirmada no     
                    puntos repetidos. puede puntuarse   
                                      nuevamente.       

  P3                Una partida con 7 Se verificó el    Aprobado
                    respuestas        resultado de 70   
                    correctas y 3     puntos y su       
                    incorrectas       registro en el    
                    obtiene 70 puntos historial.        
                    y genera un único                   
                    registro.                           

  P4                Una nueva partida Se comprobó la    Aprobado
                    con todas las     partida con 0     
                    respuestas        puntos y la       
                    incorrectas       conservación de   
                    obtiene 0 puntos, los registros     
                    sin eliminar la   anteriores.       
                    partida anterior.                   

  P5                El TOP 5 muestra  Se verificó la    Aprobado
                    los cinco mejores clasificación, el 
                    puntajes en orden orden de los      
                    descendente,      puntajes, el      
                    respetando el     desempate por     
                    orden de registro consecutivo y la  
                    en caso de        limitación a      
                    empate.           cinco resultados. 

  P6                La aplicación     Se verificó el    Aprobado
                    inicia sin un     funcionamiento    
                    historial previo  sin historial     
                    y guarda          previo y la       
                    correctamente la  generación del    
                    primera partida.  primer registro.  

  P7                Los errores de    Se probaron un    Aprobado
                    lectura o         JSON corrupto y   
                    escritura se      un fallo de       
                    informan          escritura. La     
                    claramente y no   aplicación        
                    provocan la       informó los       
                    pérdida o         errores y se      
                    sobrescritura del verificó la       
                    historial.        conservación del  
                                      historial         
                                      original.         
  -----------------------------------------------------------------------

### Evidencias de las pruebas

#### P1 --- Validación del alias

![P1 - Alias inválido](evidencias/P1.png)

#### P2 --- Validación de respuestas

![P2 - No permite avanzar sin selección](evidencias/P2.png)

#### P3 --- Cálculo y registro del puntaje

![P3 - Resultado de 70 puntos](evidencias/P3.png)

#### P4 --- Reinicio de la partida

![P4 - Resultado de 0 puntos](evidencias/P4.png)

![P4 - Historial conservado](evidencias/P4_2.png)

#### P5 --- Clasificación TOP 5

![P5 - Clasificación TOP 5](evidencias/P5_2.png)

![P5 - Consecutivos](evidencias/P5.png)

#### P6 --- Historial inexistente

![P6 - Primer registro](evidencias/P6.png)

#### P7 --- Manejo de errores y protección del historial

![P7 - Error de JSON corrupto](evidencias/P7_2.png)

![P7 - Error de escritura](evidencias/P7.png)

## Paradigma y estructuras utilizadas

-   **Programación orientada a objetos:** `Pregunta` representa los
    datos de cada pregunta y el comportamiento para comprobar una
    opción. `Partida` controla el avance, evalúa cada respuesta y
    calcula el puntaje. El estado interno de `Partida` se modifica
    mediante sus métodos.
-   **Programación dirigida por eventos:** la interfaz Tkinter reacciona
    a las acciones del usuario, como los botones y la tecla Enter.
-   **Separación de responsabilidades:** la lógica del juego
    (`modelos.py`) no depende de la interfaz ni de los archivos. La
    interfaz (`interfaz.py`) se encarga de la interacción con el jugador
    y `almacenamiento.py` administra los datos JSON.
-   **Estructuras de datos:**
    -   Lista de objetos `Pregunta` para almacenar y seleccionar las
        preguntas de cada partida.
    -   Tuplas para las opciones de cada pregunta, evitando
        modificaciones accidentales.
    -   Diccionario para relacionar el identificador de cada pregunta
        con su resultado y evitar evaluaciones repetidas.
    -   Listas y diccionarios para organizar los resultados y construir
        la clasificación.
    -   Archivos JSON para conservar información estructurada y legible.

## Control de versiones

El proyecto utiliza Git para registrar los cambios realizados durante el
desarrollo y facilitar el trabajo colaborativo entre los integrantes.

El repositorio permite consultar el historial de modificaciones y los
avances realizados en el código.

**Repositorio:** URL_DEL_REPOSITORIO

------------------------------------------------------------------------

**Trivia Caleña --- Proyecto final de Lenguajes de Programación.**
