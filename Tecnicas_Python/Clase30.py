# =================================================================
# EJERCICIOS DE FUNCIONES - COMENTADO LINEA POR LINEA
# =================================================================

# ENUNCIADO:
    # 1. Crear una funcion que incremente una variable global llamada contador
    # 2. Crear una funcion que agregue elementos a una lista global y muestre que elementos agrega
    # 3. Crear una funcion que aplique descuento a un valor

    # =================================================================
    # EJERCICIO 1: Funcion que suma 1 a un numero
    # =================================================================
    # Este nos ayudo el profe, Mateo, Thiago y yo lo pensamos con bucle...jaja..No era eso lo que se pedia..
    # Para que sea global, la variable deberia estar definida FUERA y usar 'global' dentro
def suma_cont(contador):
    res = contador + 1    # Sumo 1 al valor que recibo
    return res            # Devuelvo el resultado

# =================================================================
# EJERCICIO 2: Funcion que agrega elementos a una lista global
# =================================================================
lista_vacia = []          # Lista GLOBAL (esta definida fuera de la funcion)

def ver_elementos_de_lista(elementos):
    lista_vacia.append(elementos)   # Agrego el elemento a la lista global
    print(elementos)                # Muestro el elemento que acabo de agregar
    return lista_vacia              # Devuelvo la lista actualizada

# =================================================================
# EJERCICIO 3: Funcion que aplica descuento
# =================================================================
def descuento(valor, descuento):
    total = valor - descuento   # Resto el descuento al valor original
    print(total)                # Imprimo el resultado (funcion impura porque imprime)

    # =================================================================
    # TEORIA: FUNCION PURA, IMPURA Y MIXTA
    # =================================================================
    # - FUNCION PURA: Solo usa return, no imprime, no modifica nada externo
    # - FUNCION IMPURA: Imprime (print) o modifica variables globales
    # - FUNCION MIXTA: Hace ambas cosas

    print("\n--- LLAMANDO A LAS FUNCIONES ---")
    print(suma_cont(2))                    # LLama a suma_cont con 2, imprime 3 (pura)
    print(ver_elementos_de_lista('hola'))  # Agrega 'hola' a la lista, imprime 'hola' y la lista
    descuento(100, 20)                     # Imprime 80 (impura)

    # =================================================================
    # DEPURACION DE CODIGO (CODIGO CON ERRORES)
    # =================================================================
    print("\n--- CODIGO ORIGINAL CON ERRORES ---")

    numeros = []                            # LISTA VACIA, ESTA BIEN
    for i in range(5)                       #ERROR: FALTAN LOS DOS PUNTOS ( : )
    numero = input("Ingrese un numero") # ERROR: FALTA int() para convertir a numero
    numeros.append(numero)              # AGREGO NUMERO A LA LISTA
    suma = 0                                # VARIABLE BANDERA INICIALIZADA EN 0
    for n in numeros:                       # RECORRO CADA ELEMENTO DE LA LISTA
        suma = suma + numeros               #  ERROR: suma + numeros (numeros es la LISTA completa, no el elemento)
        promedio = suma / len(numero)           #  ERROR: len(numero) donde numero es el ULTIMO ingresado, no la lista
        print("El promedio es:" + promedio)     #  ERROR: no se puede concatenar string con numero

        # =================================================================
        # CODIGO DEPURADO (CORREGIDO)
        # =================================================================
    print("\n--- CODIGO CORREGIDO ---")

    numeros = []                                    # Lista vacia
    for i in range(5):                              #  Dos puntos agregados
        numero = int(input("Ingrese un numero: "))  #  int() agregado
        numeros.append(numero)                      # Agrego a la lista

        suma = 0                                        # Inicializo contador
        for n in numeros:                               # Recorro la lista
            suma = suma + n                             #  Uso 'n' (cada elemento), no 'numeros' (la lista entera)

            promedio = suma / len(numeros)                  #  len(numeros) es la cantidad de elementos
            print(f"El promedio es: {promedio}")            #  Uso f-string para concatenar sin problemas

            # =================================================================
            # CONCATENACION DE FUNCIONES (una funcion dentro de otra)
            # =================================================================
    print("\n--- CONCATENACION DE FUNCIONES ---")

def multiplicacion_por_si_mismo(x):
    return x * x            # Devuelve el cuadrado del numero

def sumar5(x):
    return x + 5            # Devuelve el numero mas 5

# PRIMERO se ejecuta sumar5(10) = 15
# LUEGO se ejecuta multiplicacion_por_si_mismo(15) = 225
print(multiplicacion_por_si_mismo(sumar5(10)))   # Resultado: 225

# =================================================================
# FUNCIONES CON MULTIPLES PARAMETROS
# =================================================================


def multi_por_sis(x, g):
    return g * x            # Multiplica los dos parametros

def sumar(x, g, a):
    return x + 5 + g + a    # Suma todos los parametros + 5

# EXPLICACION DE LA LLAMADA:
    # 1. PRIMERO: sumar(10, 13, 51) = 10 + 5 + 13 + 51 = 79
    # 2. SEGUNDO: sumar(4000, 124124, 3123) = 4000 + 5 + 124124 + 3123 = 131252
    # 3. TERCERO: multi_por_sis(79, 131252) = 131252 * 79 = 10,368,908
    print(multi_por_sis(sumar(10, 13, 51), sumar(4000, 124124, 3123)))

