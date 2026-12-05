# =================================================================
# MÓDULOS EN PYTHON
# =================================================================
# En programación existen dos tipos de módulos:
#   - Módulos NATIVOS: vienen con Python (random, os, math, etc.)
#   - Módulos EXTERNOS: hay que instalarlos (numpy, pandas, etc.)
# =================================================================

# =================================================================
# JUEGO 1: ADIVINAR EL NÚMERO RANDOM
# =================================================================
# Este juego genera un número secreto entre 1 y 5.
# El jugador tiene 3 intentos para adivinarlo.
# Después de cada intento, da pistas: "más alto" o "más bajo".
# =================================================================

import random  # Importo el módulo random (genera números aleatorios)
# random usa la hora exacta del sistema, le hace operaciones matemáticas y genera un número

# random.randint(1, 5) genera un número entero ALEATORIO entre 1 y 5 (incluye 1 y 5)
numero = random.randint(1, 5)  # El número secreto que hay que adivinar
print(numero)  # Esto muestra el número secreto 
print('Adivine el numero random')

cont = 0  # Contador de intentos (empieza en 0)

while cont < 3:  # El jugador tiene 3 intentos (mientras cont sea 0, 1 o 2)
    num = int(input('Ingrese su numero: '))  # El jugador ingresa un número
    
    if num == numero:  # Si adivina
        print('Excelente! Adivinaste el numero')
        break  # Sale del bucle porque ya ganó
    else:
        print('Siga adivinando')
    
    cont = cont + 1  # Aumento el contador de intentos
    
    # ============================================================
    # Pistas: después de cada intento, digo si el número es más alto o más bajo
    # ============================================================
    if cont == 1:  # Después del primer intento
        if num < numero:
            print('Mas alto')  # El número secreto es más alto que el que ingresó
        elif num > numero:
            print('Mas bajo')  # El número secreto es más bajo que el que ingresó
    
    elif cont == 2:  # Después del segundo intento
        if num < numero:
            print('Mas alto')
        elif num > numero:
            print('Mas bajo')
    
    elif cont == 3:  # Después del tercer intento (último)
        if num < numero:
            print('Mas alto')
        elif num > numero:
            print('Mas bajo')
        break  # Termina el juego (igual ya se acabaron los intentos)


# =================================================================
# JUEGO 2: PIEDRA, PAPEL O TIJERA (VERSIÓN 1 - CON ERROR)
# =================================================================

import random  # Vuelvo a importar random (no es necesario, pero no da error)

formas = ['Piedra', 'Papel', 'Tijera']  # Lista con las opciones posibles
CPU = random.choice(formas)  # La computadora elige una opción al azar

cont = 0  # Contador de rondas

while cont < 3:  # Juegan 3 rondas
    eleccion = input('Introduzca su opcion (Piedra, Papel o Tijera): ')
    if eleccion > CPU:
        print('Ganaste')
    elif eleccion == CPU:
        print('Empate')
    else:
        print('Perdiste')
    cont = cont + 1


# =================================================================
# JUEGO 2: PIEDRA, PAPEL O TIJERA (VERSIÓN 2 - UNA PARTIDA)
# =================================================================
# Esta versión juega UNA sola partida (sin while) y usa las reglas correctas.
# =================================================================

import random

formas = ['Piedra', 'Papel', 'Tijera']  # Lista con las opciones posibles
CPU = random.choice(formas)  # La computadora elige una opción al azar
jugador = input('Piedra, Papel o Tijera: ')  # El jugador elige una opción
print('La computadora eligio', CPU)

# Reglas del juego (comparaciones una por una)
if jugador == CPU:
    print('Empate')                          # Misma opción → empate
elif jugador == 'Piedra' and CPU == 'Tijera':  # Piedra aplasta Tijera
    print('Ganaste')
elif jugador == 'Papel' and CPU == 'Piedra':   # Papel envuelve Piedra
    print('Ganaste')
elif jugador == 'Tijera' and CPU == 'Papel':   # Tijera corta Papel
    print('Ganaste')
else:
    print('Perdiste')  # Cualquier otra combinación es pérdida


# =================================================================
# JUEGO 2: PIEDRA, PAPEL O TIJERA (VERSIÓN 3 - CON WHILE Y CONTADOR)
# =================================================================
# Esta versión tiene 3 rondas y usa las reglas correctas.
# Es la versión que vos querías hacer con while y contador.
# =================================================================

import random

formas = ['Piedra', 'Papel', 'Tijera']  # Lista con las opciones posibles

cont = 0  # Contador de rondas (empieza en 0)

while cont < 3:  # Se juegan 3 rondas (cont = 0, 1, 2)
    jugador = input('Piedra, Papel o Tijera: ')  # El jugador elige
    CPU = random.choice(formas)  # La computadora elige al azar en CADA ronda
    print('La computadora eligio', CPU)
    
    # Reglas del juego
    if jugador == CPU:
        print('Empate')
    elif jugador == 'Piedra' and CPU == 'Tijera':
        print('Ganaste')
    elif jugador == 'Papel' and CPU == 'Piedra':
        print('Ganaste')
    elif jugador == 'Tijera' and CPU == 'Papel':
        print('Ganaste')
    else:
        print('Perdiste')
    
    cont = cont + 1  # Aumento el contador para la próxima ronda


# =================================================================
# JUEGO 3: JUGADOR VS MONSTRUO (combate por turnos)
# =================================================================
# Este juego simula un combate por turnos.
# El jugador elige entre atacar o defenderse.
# - Si ataca: el jugador daña al monstruo
# - Si se defiende: el monstruo daña al jugador
# El juego termina cuando alguien se queda sin vida.
# =================================================================

import random

vida_jugador = 10   # Vida inicial del jugador
vida_monstruo = 20  # Vida inicial del monstruo

# El bucle continúa MIENTRAS AMBOS tengan vida (>0)
while vida_jugador > 0 and vida_monstruo > 0:
    
    # Se genera el daño que cada uno puede hacer en este turno
    ataque_de_jugador = random.randint(0, 20)   # El jugador hace entre 0 y 20 de daño
    ataque_de_monstruo = random.randint(0, 40)  # El monstruo hace entre 0 y 40 de daño
    
    eleccion = input('Atacar o defensa? ')  # El jugador elige qué hacer
    
    if eleccion == 'atacar':
        # El jugador ataca: resta el daño del jugador a la vida del monstruo
        vida_monstruo = vida_monstruo - ataque_de_jugador
        print('Vida de monstruo:', vida_monstruo)
    
    elif eleccion == 'defensa':
        # El jugador se defiende: igual recibe daño del monstruo
        vida_jugador = 0.25*(vida_jugador - ataque_de_monstruo)
        print('Vida de jugador:', vida_jugador)
    
    # Verificar si alguien murió después del turno
    if vida_monstruo <= 0:
        print('El jugador gana')
        break  # Sale del bucle porque el juego terminó
    elif vida_jugador <= 0:
        print('El monstruo gana')
        break  # Sale del bucle porque el juego terminó