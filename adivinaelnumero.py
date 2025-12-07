# Importar el módulo para números aleatorios
import random
# Variable para controlar el ciclo
tecla = ""
# Repetir hasta que el usuario presione "N" O "n"
while tecla.lower() != "N":
    print("¡Bienvenido al juego de Adivina el Número!")
    print("Elige un nivel de dificultad:")
    print("1. Fácil (1 al 10)")
    print("2. Medio (1 al 50)") 
    print("3. Difícil (1 al 100)")
    nivel = int(input("Ingresa 1, 2 o 3 según el nivel deseado:"))
    if nivel == 1:
        limite = 10
    elif nivel == 2:
        limite = 50
    elif nivel == 3:
        limite = 100
    else:
        print("Nivel inválido. Se seleccionará el nivel Fácil por defecto.")
        limite = 10
    # Generar el número secreto
    numero_secreto = random.randint(1, limite)
    print(f"Ya escogí un número entre 1 y {limite}. ¡Intenta adivinarlo!")
    intentos = 0
    intento = int(input("Escribe tu intento:"))
    # Bucle hasta que el usuario adivine el número
    while intento != numero_secreto:
        intentos += 1
        if intento < numero_secreto:
            print("El número es mayor.")
        else:
            print("El número es menor.")
        intento = int(input("Escribe tu intento:"))
    print(f"¡Correcto! Has adivinado en {intentos + 1} intentos.")
    print("-------------------------------")
    tecla = input("¿Quieres jugar de nuevo? (Presiona N para salir or cualquier otra tecla para continuar): ")
print("¡Gracias por jugar Adivina el Número!")