# ============================================================================
# GENERADOR DE CONTRASEÑAS Y FUNCIONES DE UTILIDAD
# ============================================================================
# Este código combina dos partes:
# 1. Un generador de contraseñas aleatorias
# 2. Un conjunto de funciones útiles (par/impar, mayor/menor, etc.)
# ============================================================================

# ----------------------------------------------------------------------------
# PARTE 1: IMPORTACIÓN DE MÓDULOS
# ----------------------------------------------------------------------------

import string     # Importamos el módulo 'string' que nos da acceso a grupos de 
                  # caracteres predefinidos (letras, números, símbolos, etc.)
                  # Es como una biblioteca de caracteres que Python ya tiene.
                  # NO hace falta instalarlo, ya viene con Python.

import random     # Importamos el módulo 'random' para poder elegir elementos 
                  # al azar (como una lotería de caracteres).
                  # Tampoco necesita instalación, es nativo de Python.

# ----------------------------------------------------------------------------
# TEORÍA: ¿Qué es el módulo 'string'?
# ----------------------------------------------------------------------------
# string.ascii_letters → Contiene TODAS las letras del abecedario, tanto 
#                        mayúsculas como minúsculas (a-z, A-Z).
#                        Ejemplo: "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
#                        Útil para cuando querés generar texto aleatorio.
#
# string.digits → Contiene todos los números del 0 al 9.
#                 Ejemplo: "0123456789"
#                 Útil para generar PINs o contraseñas numéricas.
#
# string.punctuation → Contiene todos los símbolos especiales y signos de 
#                      puntuación.
#                      Ejemplo: "!\"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"
#                      ¡Ojo! Las comillas dobles y simples están incluidas.
#
# NOTA IMPORTANTE: Cuando la computadora encuentra un carácter que no 
# reconoce o que no está en su tabla de caracteres, lo muestra como un 
# "cuadradito" o un cuadradito con signo de interrogación. 
# Esto pasa porque el programa no sabe cómo "dibujar" ese carácter.
# Por suerte, con string.punctuation usamos caracteres estándar que TODAS
# las computadoras reconocen.
#
# El módulo 'string' actúa como un gran "almacén" o "depósito" que contiene 
# todos estos grupos de caracteres organizados. Es como tener una caja 
# gigante donde cada tipo de carácter está en su compartimento.
# ----------------------------------------------------------------------------

# ----------------------------------------------------------------------------
# PARTE 2: FUNCIÓN GENERADORA DE CONTRASEÑAS
# ----------------------------------------------------------------------------

def contra_gen(longitud):
    """
    FUNCIÓN: contra_gen
    PROPÓSITO: Genera una contraseña aleatoria de la longitud que le pidamos.
    
    PARÁMETROS:
        longitud → Un número entero que indica cuántos caracteres tendrá 
                   la contraseña (ej: 8, 12, 16, etc.)
    
    CÓMO FUNCIONA:
        Esta función crea una "pool" (conjunto/piscina) de caracteres que 
        incluye letras, números y símbolos. Luego, elige caracteres al 
        azar de esa pool para construir la contraseña.
    
    QUÉ DEVUELVE:
        Un string (texto) con la contraseña generada.
    
    EJEMPLO:
        >>> contra_gen(8)
        'aB3!kL9$'
    """
    
    # PASO 1: Crear la "pool" o conjunto de caracteres disponibles.
    # 'contra' es como una "gran bolsa" llena de todos los caracteres posibles:
    # - string.ascii_letters → todas las letras (mayúsculas y minúsculas)
    # - string.digits → todos los números (0-9)
    # - string.punctuation → todos los símbolos (!@#$% etc.)
    # 
    # El signo '+' funciona como "unir" o "concatenar". Es como si agarráramos
    # tres bolsas diferentes y metiéramos todo en una bolsa más grande.
    # Ejemplo: si las bolsas son "abc" y "123", al unirlas queda "abc123"
    contra = string.ascii_letters + string.digits + string.punctuation
    
    # PASO 2: Inicializar la variable que contendrá la contraseña.
    # Comenzamos con un texto vacío (sin ningún carácter). 
    # Iremos agregando caracteres uno por uno.
    # Es como tener una hoja en blanco y vamos escribiendo letra por letra.
    password = ""
    
    # PASO 3: Bucle principal para construir la contraseña.
    # El 'while True' crea un bucle infinito (se repite para siempre), 
    # pero lo detendremos con 'return' que sale inmediatamente de la función.
    # ¿Por qué usar while True? Esta función está diseñada para ejecutarse
    # UNA SOLA vez y devolver el resultado. El while True asegura que
    # el return la corte inmediatamente.
    while True:
        
        # PASO 3.1: El bucle 'for' se repite tantas veces como la longitud 
        # que pidió el usuario.
        # Por ejemplo: si longitud = 8, este for se repite 8 veces.
        # La variable 'i' es un contador que NO usamos dentro del bucle,
        # solo nos sirve para repetir la cantidad exacta de veces.
        for i in range(longitud):
            
            # PASO 3.1.1: Agregar un carácter aleatorio a la contraseña.
            # 'password += ...' es una forma abreviada de escribir 
            # 'password = password + ...'.
            # Es decir: tomamos lo que ya tenía 'password' y le agregamos
            # un carácter nuevo al final.
            # 
            # 'random.choice(contra)' elige UN solo carácter al azar de 
            # nuestra "gran bolsa" llamada 'contra'. Es como meter la mano 
            # en una bolsa llena de letras, números y símbolos, y sacar uno 
            # sin mirar.
            # La probabilidad de que salga cada carácter es la misma porque
            # random.choice elige uniformemente al azar.
            # 
            # Esta es considerada la "opción más segura" porque no discrimina 
            # ningún tipo de carácter; todos tienen la misma probabilidad 
            # de salir. Esto hace que las contraseñas sean más difíciles de
            # adivinar.
            password += random.choice(contra)
        
        # PASO 4: Devolver la contraseña y salir de la función.
        # 'return' hace dos cosas:
        # 1) Devuelve el valor de 'password' (la contraseña generada)
        # 2) Termina la función inmediatamente (no sigue ejecutando el bucle)
        # 
        # ¡ATENCIÓN! Como el return está DENTRO del while True, la función
        # se ejecuta UNA SOLA vez y termina. Esto hace que el while True
        # sea redundante (podría ser un simple bloque de código sin while).
        # Pero funciona igual. Solo se ejecuta una vez y sale.
        return password


# ----------------------------------------------------------------------------
# PARTE 3: INTERACCIÓN CON EL USUARIO
# ----------------------------------------------------------------------------

# PASO 1: Pedir al usuario la longitud deseada para su contraseña.
# - 'input("...")' muestra un mensaje y espera a que el usuario escriba algo
# - 'int()' convierte lo que el usuario escribió (que inicialmente es texto)
#   a un número entero. Por ejemplo: "8" (texto) → 8 (número)
# 
# IMPORTANTE: Si el usuario escribe algo que no es un número (ej: "hola"),
# el programa dará error. Podríamos mejorar esto con try/except.
longitud = int(input('Introducir el tamaño de su contraseña: '))

# PASO 2: Llamar a la función generadora de contraseñas.
# Le pasamos la longitud que eligió el usuario y guardamos el resultado.
# La función se ejecuta, genera la contraseña, y devuelve el string.
contraseña = contra_gen(longitud)

# PASO 3: Mostrar la contraseña generada.
# print() muestra el resultado en la pantalla para que el usuario la vea.
print(contraseña)


# ----------------------------------------------------------------------------
# PARTE 4: INTENTO DE IMPORTACIÓN (HAY ERRORES)
# ----------------------------------------------------------------------------

# ¡ATENCIÓN! Estas líneas tienen problemas. Los archivos 'clase1.py' y 
# 'funciones.py' probablemente NO EXISTEN en la misma carpeta.
# 
# La instrucción 'import' se usa para traer código de otros archivos.
# Por ejemplo: import matematica  → trae el archivo 'matematica.py'
# 
# El comentario '# type: ignore' es una instrucción para que algunos 
# programas (como linters) ignoren los errores de importación, pero NO 
# soluciona el problema de que los archivos no existen.
# 
# Para que esto funcione, deberíamos tener archivos llamados 'clase1.py' y
# 'funciones.py' en la MISMA carpeta que este archivo.
#
# Como no existen, estas líneas van a dar ERROR (ModuleNotFoundError).

import clasefunciones       # Intenta importar un archivo llamado 'clase1.py' 
import funciones     # Intenta importar un archivo llamado 'funciones.py' 

# ----------------------------------------------------------------------------
# PARTE 5: DEFINICIÓN DE FUNCIONES ÚTILES
# ----------------------------------------------------------------------------
# LAS FUNCIONES QUE VIENEN A CONTINUACIÓN SON COPIAS DE LAS QUE YA ESTÁN EN 
# 'funciones.py' (y que NO se importaron correctamente).
# 
# Esto parece un error de organización: las funciones están definidas dos veces.
# 
# Lo que debería pasar es:
#   1. O se importan de 'funciones.py'
#   2. O se definen acá
# Pero hacer las dos cosas es redundante y puede causar confusión.
#
# Además, nota que las funciones están definidas ABAJO de donde se intentaron
# importar. Si las importaciones fallan (como va a pasar), las funciones
# definidas acá PODRÍAN usarse en su lugar (pero no se usan en este código).
# ----------------------------------------------------------------------------

def es_o_impar(numero):
    """
    Determina si un número es par o impar.
    
    PARÁMETROS:
        numero → el número a evaluar (debe ser entero)
    
    QUÉ HACE:
        - Si numero % 2 == 0 → el resto de dividir por 2 es 0 → es PAR
        - Si no → es IMPAR
    
    Es una función IMPURA porque imprime en pantalla (print) en lugar de 
    devolver un valor con 'return'.
    
    EJEMPLO:
        >>> es_o_impar(4)
        Es par
        >>> es_o_impar(5)
        Es impar
    
    CRÍTICA: Una función mejor sería devolver un string ("Par"/"Impar")
    o un booleano (True/False) para que se pueda reutilizar.
    """
    if numero % 2 == 0:
        print('Es par')
    else:
        print('Es impar')


def es_mayor_de_edad(edad):
    """
    Verifica si una persona es mayor de edad (18 años o más).
    
    PARÁMETROS:
        edad → la edad de la persona (debe ser entero)
    
    QUÉ HACE:
        - Si edad >= 18 → "Es mayor de edad"
        - Si edad < 18 → "Es menor de edad"
    
    NOTA: Esta función es IMPURA (imprime) y además devuelve True siempre,
    lo cual no parece muy útil. Debería devolver un booleano (True/False)
    según si es mayor o no.
    
    EJEMPLO:
        >>> es_mayor_de_edad(20)
        Es mayor de edad
        True
    """
    if edad >= 18:
      return True   
                     

def que_numero_es_mayor(numero1, numero2):
    """
    Compara dos números y dice cuál es mayor.
    
    PARÁMETROS:
        numero1 → el primer número
        numero2 → el segundo número
    
    QUÉ HACE:
        - Si numero1 > numero2 → "El numero1 es mayor a numero2"
        - Si no → "El numero2 es mayor que numero1"
    
    NOTA: Si los números son iguales, el programa no lo dice correctamente.
    En el caso de igualdad, el else se ejecuta y dice que numero2 es mayor,
    lo cual es FALSO.
    
    EJEMPLO INCORRECTO:
        >>> que_numero_es_mayor(5, 5)
        El numero2 es mayor que numero1  # ¡ERROR! Son iguales
    
    CORRECCIÓN SUGERIDA: Agregar un elif para el caso de igualdad.
    """
    if numero1 > numero2:
        print('El numero1 es mayor a numero2')
    else:   # <-- PROBLEMA: Este else incluye los casos "numero2 > numero1" Y "numero1 == numero2"
        print('El numero2 es mayor que numero1')


def la_lista_es_mayor_a_6(lista2):
    """
    Verifica si una lista tiene más de 6 elementos.
    
    PARÁMETROS:
        lista2 → la lista que queremos evaluar
    
    QUÉ HACE:
        - Si len(lista2) > 6 → "La lista es mayor a 6"
        - Si no → "La lista es menor a 6"
    
    NOTA: 'len()' es una función que cuenta cuántos elementos tiene una lista.
    También funciona con strings (cuenta letras), tuplas, diccionarios, etc.
    
    EJEMPLO:
        >>> la_lista_es_mayor_a_6([1,2,3,4,5,6,7])
        La lista es mayor a 6
        >>> la_lista_es_mayor_a_6([1,2,3])
        La lista es menor a 6
    """
    if len(lista2) > 6:
        print('La lista es mayor a 6')
    else:
        print('La lista es menor a 6')


def agregar_al_final_de_la_lista(lista, cosa_a_agregar):
    """
    Agrega un elemento al final de una lista y muestra la lista resultante.
    
    PARÁMETROS:
        lista → la lista a la que vamos a agregar (se modifica la original)
        cosa_a_agregar → el elemento que vamos a agregar (puede ser cualquier tipo)
    
    QUÉ HACE:
        - 'lista.append(cosa_a_agregar)' → agrega el elemento al final
        - 'print(lista)' → muestra la lista ya modificada
    
    Esta función MODIFICA la lista original (efecto secundario) y además imprime.
    Es una función IMPURA.
    
    EJEMPLO:
        >>> mi_lista = [1, 2, 3]
        >>> agregar_al_final_de_la_lista(mi_lista, 4)
        [1, 2, 3, 4]
        >>> mi_lista
        [1, 2, 3, 4]  # ¡La lista original fue modificada!
    """
    lista.append(cosa_a_agregar)
    print(lista)


def la_palabra_es_corta(palabra):
    """
    Determina si una palabra tiene menos de 5 letras.
    
    PARÁMETROS:
        palabra → la palabra a evaluar (string)
    
    QUÉ HACE:
        - Si len(palabra) < 5 → "La palabra es corta"
        - Si no → "La palabra NO es corta"
    
    EJEMPLO:
        >>> la_palabra_es_corta("sol")
        La palabra es corta
        >>> la_palabra_es_corta("programador")
        La palabra NO es corta
    """
    if len(palabra) < 5:
        print('La palabra es corta')
    else:
        print('La palabra NO es corta')


def suma_entre_ellos(num1, num2):
    """
    Suma dos números y devuelve el resultado.
    
    PARÁMETROS:
        num1 → primer número
        num2 → segundo número
    
    QUÉ DEVUELVE:
        La suma de num1 + num2
    
    Esta ES una función PURA porque solo calcula y devuelve un valor.
    No imprime nada, no modifica variables globales, no tiene efectos secundarios.
    
    EJEMPLO:
        >>> suma_entre_ellos(5, 3)
        8
    """
    num3 = num1 + num2
    return num3


def resta_entre_ellos(num4, num5):
    """
    Resta dos números y devuelve el resultado.
    
    PARÁMETROS:
        num4 → primer número (minuendo)
        num5 → segundo número (sustraendo)
    
    QUÉ DEVUELVE:
        num4 - num5 (el primero menos el segundo)
    
    Función PURA.
    
    EJEMPLO:
        >>> resta_entre_ellos(10, 3)
        7
    """
    num6 = num4 - num5
    return num6


def multiplicacion_entre_ellos(num7, num8):
    """
    Multiplica dos números y devuelve el resultado.
    
    PARÁMETROS:
        num7 → primer número
        num8 → segundo número
    
    QUÉ DEVUELVE:
        num7 × num8
    
    Función PURA.
    
    EJEMPLO:
        >>> multiplicacion_entre_ellos(4, 5)
        20
    """
    num9 = num7 * num8
    return num9


def dividir_entre_llos(num10, num11):
    """
    Divide dos números y devuelve el resultado.
    
    PARÁMETROS:
        num10 → numerador (el número que se divide)
        num11 → denominador (el número entre el que se divide)
    
    QUÉ DEVUELVE:
        num10 ÷ num11
    
    ¡ATENCIÓN! No hay control de división por cero. Si num11 = 0, el programa 
    dará un error (ZeroDivisionError).
    
    Función PURA pero con riesgo de error.
    
    EJEMPLO:
        >>> dividir_entre_llos(10, 2)
        5.0
        >>> dividir_entre_llos(10, 0)
        ZeroDivisionError: division by zero
    
    CORRECCIÓN SUGERIDA: Agregar una verificación:
        if num11 == 0:
            return "Error: división por cero"
    """
    num12 = num10 / num11
    return num12

