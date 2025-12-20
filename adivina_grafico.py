import tkinter as tk
import random
import pygame
# Insertar sonido
pygame.mixer.init()
sonidopuerta = pygame.mixer.Sound("puertametalica.wav")
def reproducir_sonido():
    sonidopuerta.play()

def iniciar_juego():
    nivel = nivel_var.get()
    if nivel == 1:
        limite = 10
    elif nivel == 2:
        limite = 50
    else:
        limite = 100
    numero_secreto.set(random.randint(1, limite))
    intentos.set(0)
    resultado_label.config(
        text=f"He pensado un número entre 1 y {limite}.\nIntenta descifrarlo, agente.")
    entrada.delete(0, tk.END)

def verificar_intento():
    try:
        intento = int(entrada.get())
    except:
        resultado_label.config(text="⚠️ Ingresa un número, agente.")
        return
    intentos.set(intentos.get() + 1)
    secreto = numero_secreto.get()
    if intento < secreto:
        resultado_label.config(text="Pista: el número es MAYOR.")
    elif intento > secreto:
        resultado_label.config(text="Pista: el número es MENOR.")
    else:
        resultado_label.config(
            text=f"🎉 “Agente, has descifrado el último dígito para abrir la bóveda.”\n"
                 f"Lo descifraste en {intentos.get()} intentos.")
        ventana.after(4000, reproducir_sonido)
# INTERFAZ RETRO
ventana = tk.Tk()
ventana.title("Adivina el Número")
ventana.geometry("1000x500") 
ventana.configure(bg="#1a0f00")  # Fondo color café
ambar = "#ffbb55"  # Ámbar viejo 
fondo_img = tk.PhotoImage(file="boveda.png")
fondo = tk.Label(ventana, image=fondo_img)
fondo.place(x=0, y=0, relwidth=1, relheight=1)

# Crear el título sobre la imagen
titulo = tk.Label(
    ventana,
    text="ADIVINA EL NÚMERO",
    font=("Times New Roman", 38, "italic"),
    fg=ambar,
    bg="#1a0f00")
titulo.pack(pady=10)

nivel_label = tk.Label(
    ventana, text="!Bienvenido!\nSelecciona la dificultad:",
    fg=ambar, bg="#1a0f00", font=("Courier", 18))
nivel_label.pack()

nivel_var = tk.IntVar(value=1)
tk.Radiobutton(ventana, text="Fácil (1-10)", variable=nivel_var, value=1,
               fg=ambar, bg="#1a0f00", selectcolor="#2e1a00",
               font=("Courier", 13)).pack()

tk.Radiobutton(ventana, text="Medio (1-50)", variable=nivel_var, value=2,
               fg=ambar, bg="#1a0f00", selectcolor="#2e1a00",
               font=("Courier", 13)).pack()

tk.Radiobutton(ventana, text="Difícil (1-100)", variable=nivel_var, value=3,
               fg=ambar, bg="#1a0f00", selectcolor="#2e1a00",
               font=("Courier", 13)).pack()

# Crear las variables y el botón para el juego
numero_secreto = tk.IntVar()
intentos = tk.IntVar()

boton_inicio = tk.Button(
    ventana, text="Iniciar Juego",
    command=iniciar_juego,
    fg="#1a0f00", bg=ambar,
    font=("Courier", 15, "bold"))
boton_inicio.pack(pady=10)

entrada = tk.Entry(
    ventana, 
    font=("Times New Roman", 15, "italic"), 
    justify="center")
entrada.pack()

boton_intentar = tk.Button(
    ventana, text="Intentar",
    command=verificar_intento,    fg="#1a0f00", bg=ambar,
    font=("Courier", 15, "bold"))
boton_intentar.pack(pady=12)

resultado_label = tk.Label(
    ventana, text="", fg=ambar,
    bg="#1a0f00", font=("Times New Roman", 16, "italic"))
resultado_label.pack(pady=10)

ventana.mainloop()

