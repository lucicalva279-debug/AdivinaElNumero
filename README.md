# Nombre del programa
Adivina el Número

# Datos 
- Nombre del proyecto: Adivina el Número  
- Autor: Luciana Calva  
- Materia: Lógica de programación 
- Profesora: Lilian Marlene Aman Ramos 
- Fecha: 28 de noviembre de 2025 

# Descripción breve 
Adivina el Número es un juego sencillo en Python donde el programa piensa un número secreto y el jugador intenta adivinarlo. Tiene tres niveles de dificultad (Fácil, Medio y Difícil) que cambian el rango de números posibles.

# Objetivo del programa
Permitir que una persona practique lógica de programación y control de flujo en Python jugando a adivinar un número. Además, el programa muestra conceptos básicos de programación: uso de librerías, bucles, condicionales, entrada/salida y manejo de variables.

# Funcionalidades principales
- Selección de nivel de dificultad (1 Fácil: 1–10, 2 Medio: 1–50, 3 Difícil: 1–100).  
- Generación de un número aleatorio dentro del rango elegido.  
- Bucle que va pidiendo nuevos intentos hasta que el usuario acierta.  
- Pistas que indican si el número secreto es mayor o menor que el intento.  
- Contador de intentos que muestra en cuántas veces se intentó adivinar.
- Opción para jugar de nuevo o salir.

# Archivos en Github del proyecto 
adivinaelnumero.py — implementación en consola (versión original).
adivina_grafico.py — versión con Pygame para interfaz gráfica.
README.md — documentación del proyecto (este archivo).
AdivinaElNumeroCOrrecto0Pseint.png

# Explicación del pseudocódigo y del diagrama de flujo
El diagrama de flujo se generó con PSeInt a partir del pseudocódigo del algoritmo.
1.  En el diagrama aparece la inicialización de la variable tecla como cadena.
   - Propósito: Controlar la repetición del juego (si tecla == 'N' se sale; o tecla == 'ENTER' se repite).
2. A continuación se muestra el mensaje de bienvenida y las opciones de dificultad. 
   - Aquí se nos presenta una estructura de entrada/salida: print para mostrar instrucciones e input para leer la elección del jugador.
3. Después se nos presenta una estructura de condicionales para asignar el limite. 
   - En el diagrama hay una decisión (nivel = 1 ?), seguida de ramas que llevan a otras decisiones (anidamiento). Esta compara la variable nivel con los valores esperados -> (1, 2, 3) y asigna limite ← 10 si nivel = 1, limite ← 50 si nivel = 2, y limite ← 100 si nivel = 3.
4. Generación del número secreto
   - El diagrama muestra la instrucción secreto ← Aleatorio(1, limite). Esta instrucción asigna un número aleatorio entre 1 y el límite que depende del nivel que el usuario haya escogido.
5. Explicación al jugador y preparación del bucle
   - El programa le muestra un mensaje diciendo que ya se escogió un número en el rango correspondiente.
6. Se inicia la variable intentos en 0 intentos ← 0.
   - Esto prepara el contador que registrará cuántos intentos hizo el jugador.
7. Bucle para adivinanzas (loop)
   - El diagrama contiene una estructura de repetición condicionada (while-do): mientras intento ≠ secreto, se repite el ciclo.
   - Dentro del ciclo:
     Se recibe la entrada del jugador (intento ← input() convertido a número).
     Se incrementa el contador intentos ← intentos + 1.
     Se evalúa la condición principal intento = secreto con estructuras de condicionales
        Si verdadero: le muestra el mensaje ("Correcto! Lo adivinaste en ", {intentos}, " intentos.") Lo que está entre llaves lo puse para demostrar que se insertó variables en el texto, aunque en el pseudocódigo no se necesita, es solamente para explicar.
        Si intento < secreto → mostrar “El número es mayor”.
        Si intento > secreto → mostrar “El número es menor”.
        Tras mostrar la pista, el bucle se repite solicitando otro intento en caso de que el intento sea diferente del secreto.
   - Cuando intento = secreto, se sale del bucle y muestra el mensaje anteriormente mencionado. 
8. Pregunta para jugar de nuevo
   - El diagrama muestra una instrucción de entrada: “Presiona ENTER para jugar otra vez o escribe N para salir.”
   - Se lee la variable tecla.
   - Se hace una decisión final: tecla = 'N'
        Si verdadero → mensaje de despedida y fin del algoritmo.
        Si falso → se vuelve al inicio del algoritmo (reinicio del buble).

# Explicación de los conceptos utilizados en el código con Python:

1. Importar librerías
   - Para generar un número aleatorio se necesita importar una librería, ya que Python no tiene funciones aleatorias por defecto como PSeInt -> import random, sin este módulo no podemos hacer uso de esta función numero_secreto = random.randint(1, limite) que genera un número aleatorio entero entre 1 y el límite que depende del nivel.

2. Variables
   - Definición: espacios de memoria identificados por nombre que almacenan un valor.
   - Variables usadas y su propósito:
        tecla — controla si se repite el juego o se sale -> tecla = ""
        nivel — almacena la opción de dificultad elegida por el jugador.
        limite — determina el rango superior del número aleatorio.
        numero_secreto — el valor que el jugador debe adivinar.
        intento — el valor introducido por el jugador en cada intento.
        intentos — contador de las veces que el jugador ha intentado adivinar.

3. Operadores
   - Asignación (=): almacena un valor en una variable, por ejemplo: limite = 10
   - Comparación (==, !=, <, >): evalúan relaciones entre valores y devuelven verdadero/falso, por ejemplo: if nivel == 1:
   - Aritméticos (+=): se usan en intentos = intentos += 1 (incremento).

4. Entrada, salida y tipos de datos
   - Salida: print() muestra mensajes por pantalla -> print("¡Bienvenido al juego de Adivina el Número!")
   - Entrada: input() pide al usuario que escriba algo (texto o números). Por ejemplo: nivel = int(input("Ingresa 1, 2 o 3 según el nivel deseado:"))
   - Tipo de dato: int() es una función que convierte un valor a un número entero -> intento = int(input("Escribe tu intento:"))

# Bucles y condicionales
   - Bucle while: Se repite hasta que la condición sea falsa -> while tecla.lower() != "N": Esto quiere decir que el bucle se va a ejecutar mientras la tecla sea diferente de N.
   - Condicional if/elif/else: permite tomar decisiones (por ejemplo, elegir límite según nivel o dar pistas sobre “mayor/menor”). 
        Ej: if intento < numero_secreto:
                print("El número es mayor.")

# ¿Por qué no se usaron tuplas, listas o diccionarios?

- Porque la lógica del juego solo requiere manejar valores individuales, como el nivel, el límite, el número secreto y el intento del usuario. Cada uno de estos datos se usa de forma independiente, por lo que una estructura más compleja no es necesaria.
- El flujo del juego funciona con decisiones simples:
  1. Elegir un nivel,
  2. Generar un número,
  3. Comparar el intento con el secreto,
  4. Repetir hasta adivinarlo.
- Podría haber usado diccionarios si quisiera asignar el límite de cada nivel de forma más elegante, por ejemplo {1:10, 2:50, 3:100}. Pero en este proceso de aprendizaje, se optó por condicionales, una forma más sencilla, amigable y fácil de entender.

# Explicación del juego con Tkinter y Pygame
1. Objetivo del juego:
   - Practicar el uso de variables, condicionales y funciones en Python.
   - Aprender a crear una interfaz gráfica con Tkinter  y añadir sonidos con Pygame.
2. Librerías utilizadas:
   - Tkinter: Se utiliza para crear toda la interfaz gráfica: ventana, botones, textos, opciones de dificultad y entrada del usuario. 
   - Random: Permite generar un número aleatorio.
   - Pygame: Se usa aolo para reproducir un sonido real (.wav) cuando el jugador gana.
3. Sonido:
   - pygame.mixer.init() inicia el sistema de audio.
   - Sound() carga el archivo de sonido.
   - El sonido se guarda en una variable para poder reproducirlo después.

## Funciones del programa:
->
      **Reproducir sonido**
   - def reproducir_sonido(): Esa línea define la función (reproducir_sonido()) que contiene las instrucciones para emitir un audio.
   - sonidopuerta.play(): Es una instrucción que reproduce un sonido específico
   - ventana.after() para que el sonido suene unos segundos después de ganar.
      **Iniciar juego**
   - def iniciar_juego(): Define una función para empezar el juego.
   - nivel = nivel_var.get() guarda la opción de nivel que el jugador ha seleccionado.
   - numero_secreto.set(random.randint(1, limite)): Genera el número secreto aleatorio y lo guarda en una variable especial de Tkinter.
   - Con condicionales se dicide el rango del número secreto: Por ejemplo:
       (if nivel == 1 
           limite = 10) Estos niveles se eligen mediante Radiobuttons: Todos comparten esta la variable (nivel_var), solo uno puede estar activo a la vez y el valor seleccionado se usa en la lógica.
                        nivel_var = tk.IntVar(value=1)
                        Radiobutton(..., variable=nivel_var, value=1) Fácil 
                        Radiobutton(..., variable=nivel_var, value=2) Medio  
                        Radiobutton(..., variable=nivel_var, value=3) Difícil 
   - numero_secreto.set(random.randint(1, limite)): Se genera un número aleatorio dentro del límite elegido.
   - intentos.set(0): Reinicia el contador de intentos.
   - resultado_label.config(text=...): Muestra el mensaje inicial del juego.
      **verificar_intento()**
   - Esta función se ejecuta cuando el jugador presiona el botón *Intentar*.
   - intento = int(entrada.get()): Obtiene el número escrito por el usuario con una entrada y se usa int() para convertir el texto en un número.
   - intentos.set(intentos.get() + 1): Incrementa el contador de intentos en cada jugada.
   - secreto = numero_secreto.get(): Obtiene el número secreto que fue generado al iniciar el juego.
   - Usamos condicionales para proporcionar pistas.
         if intento < secreto:
             resultado_label.config(text="Pista: el número es MAYOR.")
         elif intento > secreto:
             resultado_label.config(text="Pista: el número es MENOR.")
   - Cuando el usuario acierta se muestra un mensaje de victoria y se espera 4 segundos para reproducir el sonido de la puerta abriéndose.
         else: 
             resultado_label.config(text="Mensaje de victoria")
             ventana.after(4000, reproducir_sonido)
   -  Si el usuario acierta: Muestra el mensaje de victoria y espera **4 segundos** y luego reproduce el sonido.

## 🖼️ Interfaz gráfica

La interfaz incluye:

* Ventana principal con fondo oscuro retro.
* Imagen de fondo de una bóveda (boveda.png).
* Título
* Botones de selección de dificultad.
* Campo de entrada para el número.
* Botones para iniciar y jugar.

## Cómo ejecutar el juego

1. Instalar Python.
2. Instalar Pygame:
   pip install pygame
3. Importar Tkinter
4. Ejecutar el archivo:
   python adivina_grafico.py

## Conclusión

Este proyecto demuestra cómo combinar **lógica de programación**, **interfaz gráfica** y **sonido**, manteniendo un código claro y fácil de explicar. El uso de Tkinter permite una interacción visual sencilla, mientras que Pygame mejora la experiencia del usuario con sonidos reales. Es un juego simple, pero completo.

# Requisitos
- Extensión de python instalado en el equipo.  
- Un editor de código como Visual Studio Code para ejecutar y editar el archivo.
- Pygame y Tkinter para la pantalla gráfica.