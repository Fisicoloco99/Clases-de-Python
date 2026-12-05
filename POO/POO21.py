# ===================================================================
# VERSION 1: Piedra, Papel o Tijera con entrada de texto
# ===================================================================

import tkinter as tk  # Importa el modulo para interfaces graficas
import random         # Importa el modulo para generar numeros aleatorios

formas = ['Piedra','Papel','Tijera']  # Lista con las opciones posibles

def jugar():
    global formas                     # Hace accesible la lista global (no es necesario realmente)
    CPU = random.choice(formas)       # La computadora elige una opcion al azar
    jugador = str(opcion_jugador.get())  # Obtiene el texto del Entry (lo que escribio el usuario)
    # Reglas del juego
    if jugador == CPU:                # Si ambos eligieron lo mismo
        resultado.config(text = 'Empate') # Muestra empate
    elif jugador == 'Piedra' and CPU == 'Tijera':  # Piedra aplasta Tijera
        resultado.config(text ='Ganaste')
    elif jugador == 'Papel' and CPU == 'Piedra':   # Papel envuelve Piedra
        resultado.config(text = 'Ganaste')
    elif jugador == 'Tijera' and CPU == 'Papel':   # Tijera corta Papel
        resultado.config(text = 'Ganaste')
    elif jugador == "":               # Si no escribio nada
        resultado.config(text = 'No elegiste nada!')
    else:                             # Cualquier otra combinacion es perdida
        resultado.config(text ='Perdiste')

# Ventana principal
ventana = tk.Tk()                     # Crea la ventana
ventana.title("Piedra,Papel,Tijera")  # Pone el titulo en la barra
ventana.geometry("1080x900")          # Define el tamaño de la ventana (ancho x alto)

opcion_jugador = tk.Entry(ventana)    # Caja de texto donde el usuario escribe su opcion
opcion_jugador.pack()                 # Coloca el Entry en la ventana (apilado verticalmente)

boton_jugar = tk.Button(ventana, text="Jugar", command=jugar)  # Boton que llama a jugar()
boton_jugar.pack()                    # Coloca el boton

resultado = tk.Label(ventana,text='Resultado:')  # Etiqueta que mostrara el resultado
resultado.pack()                      # Coloca la etiqueta

ventana.mainloop()                    # Bucle principal que mantiene la ventana abierta


# ===================================================================
# VERSION 2: Piedra, Papel o Tijera con botones para cada opcion
# ===================================================================


formas = ['Piedra','Papel','Tijera']  # Lista con las opciones posibles

def eleccion_papel():
    global formas
    CPU = random.choice(formas)       # La computadora elige una opcion al azar
    jugador = "Papel"                 # El jugador elige Papel (fijo)
    # Reglas del juego
    if jugador == CPU:
        resultado.config(text = 'Empate')
    elif jugador == 'Papel' and CPU == 'Tijera':  # Papel pierde contra Tijera
        resultado.config(text ='Perdiste')
    elif jugador == 'Papel' and CPU == 'Piedra':   # Papel gana a Piedra
        resultado.config(text ='Ganaste')
    elif jugador == "":
        resultado.config(text ='No elegiste nada!')
    else:
        resultado.config(text ='Perdiste')

def eleccion_piedra():
    global formas
    CPU = random.choice(formas)
    jugador = "Piedra"                # El jugador elige Piedra
    if jugador == CPU:
        resultado.config(text = 'Empate')
    elif jugador == 'Piedra' and CPU == 'Tijera':  # Piedra gana a Tijera
        resultado.config(text ='Ganaste')
    elif jugador == 'Piedra' and CPU == 'Papel':   # Piedra pierde contra Papel
        resultado.config(text = 'Perdiste')
    elif jugador == "":
        resultado.config(text = 'No elegiste nada!')
    else:
        resultado.config(text ='Perdiste')

def eleccion_tijera():
    global formas
    CPU = random.choice(formas)
    jugador = "Tijera"                # El jugador elige Tijera
    if jugador == CPU:
        resultado.config(text = 'Empate')
    elif jugador == 'Tijera' and CPU == 'Papel':  # Tijera gana a Papel
        resultado.config(text ='Ganaste')
    elif jugador == 'Tijera' and CPU == 'Piedra':   # Tijera pierde contra Piedra
        resultado.config(text = 'Perdiste')
    elif jugador == "":
        resultado.config(text = 'No elegiste nada!')
    else:
        resultado.config(text ='Perdiste')

# Ventana principal
ventana = tk.Tk()
ventana.title("Piedra,Papel,Tijera")
ventana.geometry("1080x900")

# Tres botones, cada uno llama a su funcion correspondiente
boton_papel = tk.Button(ventana, text="Papel", command=eleccion_papel)
boton_papel.pack()
boton_tijera = tk.Button(ventana, text="Tijera", command=eleccion_tijera)
boton_tijera.pack()
boton_piedra = tk.Button(ventana, text="Piedra", command=eleccion_piedra)
boton_piedra.pack()

resultado = tk.Label(ventana,text='Resultado:')
resultado.pack()

ventana.mainloop()


# ===================================================================
# VERSION 3: Tamagotchi (simulador de mascota virtual)
# ===================================================================

# Variables globales para los atributos de la mascota
hambre = 50     # Nivel de hambre (0 = sin hambre, valores altos = mucha hambre)
energia = 100   # Nivel de energia

# Funcion para actualizar la interfaz (muestra valores y mensajes)
def actualizar():
    global hambre
    global energia
    # Actualiza la etiqueta de estado con los numeros actuales
    estado.config(text=f"Hambre:{hambre},Energia:{energia}")
    
    # Mensajes segun el nivel de energia (rangos)
    if energia in range(0,51):
        mensaje.config(text="No tengo energia")
    elif energia in range(51,101):
        mensaje.config(text="Tengo energia")
    elif energia in range(101,151):   
        mensaje.config(text="Tengo mucha energia")
    
    # Mensajes segun el nivel de hambre (rangos)
    if hambre in range(1,51):
        mensaje.config(text="No tengo hambre")
    elif hambre in range(51,101):
        mensaje.config(text="Tengo hambre")
    elif hambre in range(51,151):   # Tambien se solapa (deberia ser 101-150)
        mensaje.config(text="Tengo mucha hambre")

def alimentar():
    global hambre
    global energia
    hambre -= 10                     # Al comer, el hambre disminuye
    energia += 10                    # Y la energia aumenta
    actualizar()                     # Refresca la interfaz
    if hambre <= 0:
        hambre = 0                   # Evita que el hambre sea negativa

def jugar():
    global hambre
    global energia
    hambre += 10                     # Jugar aumenta el hambre
    energia -= 10                    # Y disminuye la energia
    actualizar()
    if hambre == 150:                # Si el hambre llega a 150, se reinicia a 0
        hambre = 0                   # Reinicio

# Ventana principal
ventana = tk.Tk()
ventana.title("Tamagotchi ")
ventana.geometry("1080x900")

# Carga una imagen (asegurate de que la ruta sea correcta)
gato_feliz = tk.PhotoImage(file = "/home/programacion8/Descargas/Nueva carpeta/g.png")

# Etiqueta con el titulo
titulo = tk.Label(ventana,text = "Tamagotchi  Life", font = ['Comic Sans',20])
titulo.pack()

# Botones para interactuar
boton_alimentar = tk.Button(ventana, text="Le diste de comer", command=alimentar)
boton_alimentar.pack()
boton_jugar = tk.Button(ventana, text="Esta jugando", command=jugar)
boton_jugar.pack()

# Etiquetas para mostrar mensajes y estado
mensaje = tk.Label(ventana,text=f"Estado de hambre:")
mensaje.pack()
estado = tk.Label(ventana,text=f"Estado de hambre:")
estado.pack()

# Muestra la imagen de la mascota
mascota = tk.Label(ventana,image=gato_feliz)
mascota.pack()

ventana.mainloop()