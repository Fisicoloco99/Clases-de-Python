#CODIGO MAL: DEPURACION
import random
import time
import os

letras = list("nqtuesoroeoaytldsb")

objetivo = "esotuboquedolerstanly"

intentos = 0

while True:

    combinacion = ""


    random.shuffle(letras)


    combinacion = "".join(letras)

    intentos += 1


    os.system("clear")

    print("=" * 50)
    print(" BUSCANDO LA FRASE ")
    print("=" * 50)

    print(f"\nIntentos: {intentos}\n")


    for letra in combinacion:
        print(letra, end="", flush=True)
        time.sleep(0.001)

        print("\n")


        if combinacion == objetivo:
            print("FRASE ENCONTRADA!")
            break


        time.sleep(0.1)
        # ===================================================================
        # IMPORTACION DE MODULOS
        # ===================================================================

import random   # Importa el modulo random - permite generar numeros aleatorios, mezclar listas, etc.
import time     # Importa el modulo time - permite usar funciones relacionadas con el tiempo (pausas, medicion)
import os       # Importa el modulo os - permite interactuar con el sistema operativo (limpiar pantalla, archivos)


# ===================================================================
# CONFIGURACION INICIAL
# ===================================================================

# La variable 'letras' es una lista que contiene todas las letras disponibles
# como un "pool" o "bolsa" de letras para formar combinaciones
# Originalmente tiene 18 letras, pero la frase objetivo tiene 21 letras
# Se completo manualmente agregando las letras que faltaban
letras = list("nqtuesolroeoaytldsoeb")   # Convierte el string en una lista de caracteres

# Estas lineas estan comentadas pero servirian para verificar la cantidad de letras
# print(len(letras))   # Usar len() para saber cuantas letras hay en el pool
# print(len(objetivo)) # Usar len() para saber cuantas letras tiene la frase objetivo

# La variable 'objetivo' es la frase que queremos formar
# Es una frase en español: "esotuvoquedolerstanly"
# (Nota: podria ser una frase como "esto tuvo que doler stanly" sin espacios)
objetivo = "esotuvoquedolerstanly"

# Variable contador que lleva registro de cuantos intentos lleva el programa
# Empieza en 0 y se incrementa en cada iteracion del bucle
intentos = 0


# ===================================================================
# BUCLE PRINCIPAL - BUSQUEDA POR FUERZA BRUTA
# ===================================================================

while True:      # Bucle infinito - se ejecuta hasta que encuentre la frase (break)

    # Reinicio la variable 'combinacion' como string vacio en cada intento
    # Esto asegura que no se acumulen caracteres de intentos anteriores
    combinacion = ""

    # random.shuffle() mezcla los elementos de la lista de forma aleatoria
    # Es como barajar un mazo de cartas - las letras cambian de posicion
    random.shuffle(letras)

    # "".join(letras) convierte la lista de letras en un string
    # El "" vacio significa "unir sin poner nada entre las letras"
    # Es similar a concatenar todos los caracteres uno tras otro
    combinacion = "".join(letras)

    # Incremento el contador de intentos
    # Es equivalente a: intentos = intentos + 1
    intentos += 1

    # os.system("clear") limpia la pantalla de la terminal
    # En Windows seria os.system("cls")
    # Esto hace que se vea mas ordenado, como si la pantalla se actualizara
    os.system("clear")

    # DECORACION - solo para que se vea mas lindo
    print("=" * 50)           # Imprime 50 veces el signo "="
    print(" BUSCANDO LA FRASE ")   # Titulo
    print("=" * 50)           # Imprime 50 veces el signo "="

    # Muestro cuantos intentos van hasta ahora
    # El \n es un salto de linea
    print(f"\nIntentos: {intentos}\n")

    # Bucle que recorre la combinacion actual letra por letra
    # Por cada letra en el string 'combinacion', la imprime
    for letra in combinacion:
        # end="" evita que print() haga un salto de linea despues de cada letra
        # flush=True fuerza a que se imprima inmediatamente (no espera a acumular)
        # El resultado es que las letras se imprimen una al lado de la otra
        print(letra, end="", flush=True)

        print("\n")   # Dos saltos de linea al final, solo decorativo

        # CONDICION DE SALIDA
        # Si la combinacion actual es EXACTAMENTE igual a la frase objetivo
        # (mismas letras en el mismo orden), entonces encontramos la frase
        if combinacion == objetivo:
            print("FRASE ENCONTRADA!")   # Mensaje de exito
            break   # Rompe el bucle while True - termina el programa


        # ===================================================================
        # IMPORTACION DE FUNCIONES DESDE OTROS ARCHIVOS
        # ===================================================================

        # 'import funciones' importa todo el contenido del archivo 'funciones.py'
        # Para que esto funcione, debe existir un archivo llamado 'funciones.py'
        # en la misma carpeta que este script
import funciones

# Una vez importado el modulo, podemos llamar a las funciones que contiene
# La sintaxis es: nombre_del_modulo.nombre_de_la_funcion()

funciones.contar()                 # Llama a la funcion 'contar()' del modulo funciones
funciones.contar_positivos()       # Llama a la funcion 'contar_positivos()'
funciones.agregar_al_final_de_la_lista()   # Llama a la funcion que agrega elementos a una lista
funciones.contador_vocales()       # Llama a la funcion que cuenta vocales en un texto