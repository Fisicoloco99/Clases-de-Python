# ===================================================================
# JUEGO DEL AHORCADO
# ===================================================================
# Este programa implementa el clásico juego del ahorcado donde el
# jugador debe adivinar una palabra secreta letra por letra.
# Tiene 6 intentos (vidas) antes de perder.
# ===================================================================

import random  # Importo el módulo random para elegir palabras al azar

# Variables globales (definidas fuera de las funciones)
letras_acertadas = []   # Lista que guarda las letras que el jugador adivinó correctamente
letras_intentadas = []  # Lista que guarda las letras que el jugador ya intentó (incluye repetidas)

# ===================================================================
# FUNCIÓN 1: elegir_palabra()
# ===================================================================
# Propósito: Selecciona una palabra al azar de una lista predefinida
# Parámetros: lista (la lista de palabras disponibles)
# Retorna: Una palabra elegida aleatoriamente
# ===================================================================
def elegir_palabra(lista):
    # NOTA: Este parámetro 'lista' recibe la lista, pero luego la sobrescribe
    lista = ['entropia','algoritmo','clementina','criollo','pabellon','sinergia','binario','vortice','matriz','zenit']
    palabra_secreta = random.choice(lista)  # random.choice() elige un elemento al azar
    return palabra_secreta  # Devuelvo la palabra elegida

# ===================================================================
# FUNCIÓN 2: verificar_ganaste()
# ===================================================================
# Propósito: Verifica si el jugador ha adivinado todas las letras
# Parámetros:
#   - palabra_secreta: la palabra que hay que adivinar
#   - letras_acertadas: lista de letras que el jugador ya acertó
# Retorna: True si ganó, False si todavía faltan letras
# ===================================================================
def verificar_ganaste(palabra_secreta, letras_acertadas):
    # Recorro cada letra de la palabra secreta
    for letra in palabra_secreta:
        # Si encuentro UNA SOLA letra que NO está en las acertadas
        if letra not in letras_acertadas:
            return False  # Todavía no ganó (falta al menos una letra)
    # Si salí del for sin encontrar ninguna letra faltante
    return True  # ¡Todas las letras están! El jugador GANÓ

# ===================================================================
# FUNCIÓN 3: jugar()
# ===================================================================
# Propósito: Contiene la lógica principal del juego
# Parámetros: palabra - lo que el usuario respondió a "¿EMPEZAR?" (S o N)
# ===================================================================
def jugar(palabra):
    # Solo entro al juego si el usuario respondió 's' o 'S' (Sí)
    if palabra == 's' or palabra == 'S':

        # Inicializo variables del juego
        vida = 6      # El jugador empieza con 6 vidas
        cont = 0      # Contador de fallos (cuando llega a 6, pierde)

        # Mensajes de bienvenida (solo decorativos)
        print(f"==================EL AHORACADO=================================================")
        print(f"================= TU VIDA ES:{vida}============================================")
        print(f"==================¿LISTO O NO? EMPECEMOS EL JUEGO!=============================")
        print(f"===============================================================================")

        # Reinicio las listas para esta partida (las locales, no las globales)
        letras_acertadas = []  # Aquí voy a guardar las letras que el jugador acierta

        # Lista de palabras posibles (sin tildes para facilitar el juego)
        lista = ['entropia','algoritmo','clementina','criollo','pabellon','sinergia','binario','vortice','matriz','zenit']

        # Elijo una palabra secreta al azar llamando a la función elegir_palabra()
        palabra_secreta = elegir_palabra(lista)

        # ============================================================
        # BUCLE PRINCIPAL DEL JUEGO
        # ============================================================
        # El juego continúa mientras el jugador tenga menos de 6 fallos
        while cont < 6:

            # Muestro la lista de palabras (esto es solo para测试, no debería estar en un juego real)
            print(f"Lista con palabras a adivinar:{lista}")

            # Pido al jugador que ingrese una letra
            jugador = str(input('Introducir SOLO una letra:'))

            # --------------------------------------------------------
            # VALIDACIÓN 1: ¿El jugador ingresó más de una letra?
            # --------------------------------------------------------
            if len(jugador) != 1:
                print(f"Ingresaste mas de una letra, esta mal! Por favor, proba de nuevo")
                continue  # Vuelvo al inicio del while sin restar vida

            # --------------------------------------------------------
            # VALIDACIÓN 2: ¿El jugador ingresó un número o símbolo?
            # --------------------------------------------------------
            if not jugador.isalpha():
                print("ERROR: Solo letras (a-z)")
                continue  # Vuelvo al inicio del while sin restar vida

            # --------------------------------------------------------
            # CASO 1: La letra YA ESTÁ en las letras acertadas (repetida)
            # --------------------------------------------------------
            if jugador in letras_acertadas:
                letras_intentadas.append(jugador)  # La guardo en la lista de intentos fallidos
                print(f"Lista de palabras repetidas:{letras_intentadas}")

            # --------------------------------------------------------
            # CASO 2: La letra ESTÁ en la palabra secreta (ACIERTO)
            # --------------------------------------------------------
            elif jugador in palabra_secreta:
                print(f"Vas bien! Pero no festejes tan pronto! Te falta adivinar mas letras!")
                letras_acertadas.append(jugador)  # Agrego la letra a las acertadas
                print(f"Progreso: {letras_acertadas}")  # Muestro las letras acertadas hasta ahora

                # Verifico si con esta letra el jugador ya ganó
                if verificar_ganaste(palabra_secreta, letras_acertadas):
                    print(f"Ganaste! La palabra secreta es: {palabra_secreta}")
                    break  # Salgo del while porque el juego terminó (VICTORIA)

            # --------------------------------------------------------
            # CASO 3: La letra NO está en la palabra secreta (FALLO)
            # --------------------------------------------------------
            else:
                cont = cont + 1  # Aumento el contador de fallos
                vida = vida - 1  # Disminuyo las vidas

                # Mensajes según el número de fallo (solo decorativos)
                if cont == 1:
                    print(f"No, segui participando")
                    print(f"Te quedan {vida} ")
                elif cont == 2:
                    print(f"Bueno, le pifeaste de nuevo.")
                    print(f"Te quedan {vida} ")
                elif cont == 3:
                    print(f"Segui masoquista")
                    print(f"Te quedan {vida} ")
                elif cont == 4:
                    print(f"VAS MAL! MUY MAL! DEMASIADO MAL!")
                    print(f"Te quedan {vida} ")
                elif cont == 5:
                    print(f"TE GUSTA EL PELIGRO? PORQUE SOLO TE QUEDA ULTIMA CHANCE!")
                    print(f"Te quedan {vida} ")
                elif cont == 6:
                    print(f"Game Over!")
                    break  # Salgo del while porque el juego terminó (DERROTA)

# ===================================================================
# PROGRAMA PRINCIPAL (ejecución)
# ===================================================================

# Creo la lista de palabras disponibles para el juego (sin tildes)
lista = ['entropia','algoritmo','clementina','criollo','pabellon','sinergia','binario','vortice','matriz','zenit']

# Elijo una palabra al azar (esto es solo para, después no se usa realmente)
palabra_al_azar = elegir_palabra(lista)

# Pregunto al jugador si quiere empezar
empezar = str(input('EMPEZAR ¿S/N?'))

# Lanzo el juego llamando a la función jugar() con la respuesta del usuario
jugar_juego = jugar(empezar)
import os#Importo el sistema operativo, manipula archivos, directorios, capertas y demas
# Digamos que tengo un archivo y me permite saber el directorio
os.getcwd()         #Nos permite ver la ruta del archivo que querramos
print(os.getcwd())  #/home/programador4/Documentos/programador4
print(os.listdir()) #Muestra en que archivo estamos, mnuestra archivos internos
os.path.exist()     #Esto es para renombrar un archivo existente
os.path.join()      #Permite crear rutas compatibles,entrar a rutas y mucho mas
os.path.getsize()   #Me da el tamaño del archivo que yo quiero
os.path.isfile()    #Diferencia de un archivo,son para preguntar
os.path.isdir()     #Diferencia de una carpeta, son para preguntar
os.makedirs()       #Crear varias carpetas, puede ser usado para virus
os.chdir            #Cambiamos de ruta de carpeta
os.rmdir()          #Remueve carpeta vacias
