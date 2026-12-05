# =================================================================
# CLASE 23-4-2026 - CORREGIDO Y COMENTADO
# =================================================================

# ----------------------------------------
# PARTE 1: VARIABLES GLOBALES
# ----------------------------------------

usuario = 'UBA98'
contrasena = 'Exactas26'

# ----------------------------------------
# PARTE 2: MENÚ PRINCIPAL
# ----------------------------------------

print('-------------------------Eliga una opcion------------------------------------------')
print('1.Registrarse')
print('2.Ingresar')
op = input('Ingrese su opcion seleccionada: ')  # <-- CORREGIDO: agregué : al final

# ----------------------------------------
# PARTE 3: DEFINICIÓN DE FUNCIONES
# ----------------------------------------

# ------------------------------------------------------------
# FUNCIÓN 1: detecta_vocal
# ------------------------------------------------------------
# Detecta si hay vocales en las dos palabras que recibe
def detecta_vocal(palabra1, palabra2):
    for letra in palabra1:
        # CORREGIDO: saqué el espacio que había antes de 'i'
        if letra == 'a' or letra == 'e' or letra == 'i' or letra == 'o' or letra == 'u':
            print('El usuario posee caracteres con vocales')
    for letra in palabra2:  # <-- CORREGIDO: saqué este for de adentro del otro
        # CORREGIDO: saqué el espacio que había antes de 'i'
        if letra == 'a' or letra == 'e' or letra == 'i' or letra == 'o' or letra == 'u':
            print('La contraseña posee caracteres con vocales')
    return True

# ------------------------------------------------------------
# FUNCIÓN 2: detectar_numeros
# ------------------------------------------------------------
# Detecta si hay números en las dos palabras que recibe
def detectar_numeros(number1, number2):
    for i in number1:
        if i == '1' or i == '2' or i == '3' or i == '4' or i == '5' or i == '6' or i == '7' or i == '8' or i == '9' or i == '0':
            print('El usuario posee caracteres numericos')
    for i in number2:  # <-- CORREGIDO: saqué este for de adentro del otro
        if i == '1' or i == '2' or i == '3' or i == '4' or i == '5' or i == '6' or i == '7' or i == '8' or i == '9' or i == '0':
            print('La contraseña posee caracteres numericos')
    return True

# ------------------------------------------------------------
# FUNCIÓN 3: tamano_contrasena
# ------------------------------------------------------------
# Verifica que la contraseña tenga al menos 6 caracteres
def tamano_contrasena(password):
    if len(password) < 6:
        print('Contraseña incorrecta. Debe tener entre 6 a 12 caracteres')
    elif len(password) == 0:
        print('INGRESE UN DATO!')
    else:
        print('Contraseña correcta')
    return True

# ------------------------------------------------------------
# FUNCIÓN 4: comparacion_de_datos
# ------------------------------------------------------------
# Compara los datos ingresados con los datos correctos
def comparacion_de_datos(usser, password):
    if password == contrasena and usser == usuario:
        print('Datos ingresados correctos')
        return True  # <-- CORREGIDO: si son correctos, devuelvo True
    elif password == '' or usser == '':  # <-- CORREGIDO: comparo los parámetros, no las variables globales
        print('Datos vacios, por favor INGRESE DATOS!')
        return False
    else:
        print('Datos ingresados incorrectos. Vuelva a ingresar datos')
        return False

# ----------------------------------------
# PARTE 4: PROGRAMA PRINCIPAL (LOGUEO)
# ----------------------------------------

cont = 0  # Contador de intentos

while cont < 3:
    op == input('Ingrese una opcion')
    # ========================================
    # OPCIÓN 1: REGISTRARSE
    # ========================================
    if op == '1':
        print('Ingrese su usuario y contrasena')
        usuario2 = input('Ingrese su usuario: ')  # <-- CORREGIDO: saqué str() porque input ya devuelve string
        contrasena2 = input('Ingrese su contrasena: ')
        
        # Llamo a las funciones de verificación
        vocales = detecta_vocal(usuario2, contrasena2)
        numeros = detectar_numeros(usuario2, contrasena2)
        tamaño_de_contrasena = tamano_contrasena(contrasena2)
        datos = comparacion_de_datos(usuario2, contrasena2)
        
        cont = cont + 1  # Aumento el contador después del intento
    
    # ========================================
    # OPCIÓN 2: INGRESAR (LOGUEARSE)
    # ========================================
    elif op == '2':
        usuario2 = input('Ingrese su usuario: ')
        contrasena2 = input('Ingrese su contrasena: ')
        
        # Llamo a la función que compara los datos
        datos = comparacion_de_datos(usuario2, contrasena2)
        
        # Si los datos son correctos, salgo del bucle con break
        if datos == True:
            print('Bienvenido al sistema')
            break
        
        cont = cont + 1  # Aumento el contador después del intento
        
        # Si llegó a 3 intentos, bloqueo sesión
        if cont == 3:
            print('Demasiados intentos! Se bloqueara sesion')
    
    # ========================================
    # OPCIÓN INVÁLIDA (no es 1 ni 2)
    # ========================================
    else:
        print('Opción inválida. Solo puede elegir 1 o 2')
        break

# ----------------------------------------
# PARTE 5: MÓDULO RANDOM (JUEGO DE ADIVINAR)
# ----------------------------------------

# ------------------------------------------------------------
# TEORÍA: En programación existen dos tipos de módulos:
#   - Módulos nativos: vienen con Python (random, os, math, etc.)
#   - Módulos externos: hay que instalarlos (numpy, pandas, etc.)
# ------------------------------------------------------------

import random  # random crea datos aleatorios usando el horario del sistema

# Quiero un número random entre 1 y 5
numero = random.randint(1, 5)  # randint(inicio, fin)
print("Número aleatorio generado:", numero)

print('Adivine el numero random')

cont = 0  # Reinicio el contador para el juego
while cont < 3:
    num = int(input('Ingrese su numero: '))
    
    if num == numero:
        print('Excelente! Adivinaste el numero')
        break  # Si adivina, sale del bucle
    else:
        print('Siga adivinando')
    
    cont = cont + 1  # Aumento el contador de intentos

# Si no adivinó después de 3 intentos, el programa termina normalmente