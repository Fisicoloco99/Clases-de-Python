# =================================================================
# RECURSIVIDAD - EJEMPLOS COMPLETOS Y EXPLICADOS
# =================================================================
# La recursividad es una tecnica donde una funcion se llama a si misma
# Toda funcion recursiva necesita:
    #   1. Un CASO BASE (condicion que detiene la recursion)
    #   2. Un CASO RECURSIVO (la funcion se llama a si misma)
    # =================================================================

# =================================================================
# EJEMPLO 1: SERIE DE FIBONACCI (RECURSIVO)
# =================================================================
# Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34...
# Cada numero es la suma de los dos anteriores
# f(0) = 0, f(1) = 1, f(n) = f(n-1) + f(n-2)

def fibonacci(numero):  
    # CASO BASE 1: Si el numero es 0, devuelvo 0
    if numero == 0:
        return 0

    # CASO BASE 2: Si el numero es 1, devuelvo 1
    if numero == 1:
        return 1

    # Imprimo el numero actual para ver el proceso (debug)
    print(numero)

    # CASO RECURSIVO: llamo a la funcion dos veces y sumo sus resultados
    # Esto genera un arbol de llamadas recursivas
    return fibonacci(numero - 1) + fibonacci(numero - 2)  # genero un bucle, recursividad! Es un tipo de bucle

    # Llamo a la funcion con el numero 10
    # El for va de menor a mayor (1,2,3...), la recursion va de mayor a menor (10,9,8...)
    print(fubonacci(10))  # este es el numero con el que empiezo, algo que en el for es distinto, en el for vamos de a a z y en el recursividad de z a a!


    # =================================================================
    # EJEMPLO 2: SUMA DE NUMEROS DEL 1 AL N (RECURSIVO)
    # =================================================================
    # suma(5) = 5 + 4 + 3 + 2 + 1 = 15

def suma(n):
    # CASO BASE: cuando n llega a 1, termino
    if n == 1:
        return 1
    # CASO RECURSIVO: n + suma de los numeros anteriores
    else:
        return n + suma(n - 1)

    print(suma(5))  # Resultado: 15


    # =================================================================
    # EJEMPLO 3: CUENTA REGRESIVA CON SUMA (RECURSIVO)
    # =================================================================
    # Esta funcion imprime los numeros y devuelve la suma total

def cuenta_regresiva(n):
    # CASO BASE: cuando n llega a 0, termino
    if n == 0:
        return 0
    # CASO RECURSIVO: imprimo, luego sumo n + los numeros siguientes
    else:
        print(n)                    # Imprimo el numero actual
        return n + cuenta_regresiva(n - 1)  # Sumo y sigo bajando

    # =================================================================
    # EJEMPLO 4: CONTAR LETRAS DE UNA PALABRA (RECURSIVO)
    # =================================================================
    # Esta funcion cuenta cuantas letras tiene una palabra usando recursion

def cuente_las_letras(palabra):
    # CASO BASE: si la palabra esta vacia (string vacio), no hay letras que contar
    if palabra == "":  # caso base
        return 0
    # CASO RECURSIVO: 1 + contar las letras del resto de la palabra
    else:
        print(palabra)  # Imprimo la palabra actual para ver el proceso
        # palabra[1:] es un SLICE que toma desde la posicion 1 hasta el final
        # Ejemplo: "Hola"[1:] = "ola"
        return 1 + cuente_las_letras(palabra[1:])  # slice

    print(cuente_las_letras('Hola'))  # Resultado: 4


    # =================================================================
    # EXPLICACION TEORICA DE RECURSIVIDAD
    # =================================================================
    #
    # QUE ES LA RECURSIVIDAD?
    # Es una tecnica de programacion donde una funcion se llama a si misma
    # para resolver un problema dividiendolo en subproblemas mas pequenos.
    #
    # PARTES DE UNA FUNCION RECURSIVA:
        # 1. CASO BASE: la condicion que detiene la recursion (evita bucles infinitos)
        # 2. CASO RECURSIVO: la funcion se llama a si misma con un argumento mas pequeno
        #
        # DIFERENCIA ENTRE RECURSION Y FOR:
            # - FOR: iteracion explicita, va de menor a mayor (1,2,3,4...)
            # - RECURSION: la funcion se llama a si misma, va de mayor a menor (10,9,8...)
            #
            # VENTAJAS DE LA RECURSION:
                # - Codigo mas limpio y elegante para ciertos problemas (arboles, grafos)
                # - Facil de entender para problemas con estructura recursiva natural
                #
                # DESVENTAJAS DE LA RECURSION:
                    # - Consume mas memoria (cada llamada se guarda en la pila)
                    # - Puede ser mas lenta que un bucle for
                    # - Riesgo de error "RecursionError" si no hay caso base o es muy profunda


                    # =================================================================
                    # DIFERENCIAS ENTRE FUNCION RECURSIVA Y FOR (RESUMEN)
                    # =================================================================
                    #
                    # | CARACTERISTICA     | FOR (ITERATIVO)        | RECURSION              |
                    # |--------------------|------------------------|------------------------|
                    # | Direccion          | De menor a mayor       | De mayor a menor       |
                    # | Uso de memoria     | Poca                   | Mucha (pila de llamadas)|
                    # | Claridad           | Simple                 | Elegante pero complejo |
                    # | Riesgo             | Bucle infinito         | RecursionError         |
                    # | Velocidad          | Rapida                 | Mas lenta              |


                    # =================================================================
                    # EJEMPLO ADICIONAL: FACTORIAL (RECURSIVO)
                    # =================================================================
                    # factorial(5) = 5 * 4 * 3 * 2 * 1 = 120, este ejemplo lo copie de un libro de la facultad, es una forma , hay varias formas de hacer el factorial

def factorial(n):
    # CASO BASE: factorial de 0 o 1 es 1
    if n <= 1:
        return 1
    # CASO RECURSIVO: n * factorial del numero anterior
    else:
        return n * factorial(n - 1)

    print(f"Factorial de 5: {factorial(5)}")  # 120


    # =================================================================
    # EJEMPLO ADICIONAL: POTENCIA (RECURSIVO)
    # =================================================================
    # potencia(2, 4) = 2 * 2 * 2 * 2 = 16 , otro ejemplo que me copie de uno de los libros de la facultad

def potencia(base, exponente):
    # CASO BASE: cualquier numero elevado a 0 es 1
    if exponente == 0:
        return 1
    # CASO RECURSIVO: base * potencia(base, exponente - 1)
    else:
        return base * potencia(base, exponente - 1)

    print(f"2 elevado a la 4: {potencia(2, 4)}")  # 16


    # =================================================================
    # DIFERENCIA ENTRE FOR Y RECURSION CON EJEMPLOS VISUALES
    # =================================================================
    #
    # FOR (iterativo) - va de 1 a 5:
        # i=1, i=2, i=3, i=4, i=5  (de menor a mayor)
        #
        # RECURSION - va de 5 a 1:
            # suma(5) -> suma(4) -> suma(3) -> suma(2) -> suma(1) -> 1
            # (de mayor a menor)

                        # pycharm - es un IDE (entorno de desarrollo), no una funcion
                        # antigravity - modulo de python que abre una tira comica de xkcd
                        #funciones mixtas
                        #crear codigos
                        #depuracion/deteccion de errores
                        # junio 16-18/6 3 horas, 5 teoricas, 5 practicas
                        #7 para aprobar