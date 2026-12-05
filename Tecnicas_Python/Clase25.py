# ===================================================================
# IMPORTACIÓN DE MÓDULOS Y FUNCIONES
# ===================================================================

# PRIMERA FORMA: Importar el módulo completo
# "import Biblioteca" carga todo el archivo 'Biblioteca.py'
# Para usar sus funciones hay que poner "Biblioteca.nombre_funcion()"
import Biblioteca #type:ignore

# SEGUNDA FORMA: Importar funciones específicas directamente
# Con "from modulo import funcion1, funcion2" se evita poner el nombre del módulo
# Es más directo y limpio cuando solo usas unas pocas funciones
from Biblioteca import (   
    suma_entre_ellos,           # Función que suma dos números
    resta_entre_ellos,          # Función que resta dos números
    multiplicacion_entre_ellos, # Función que multiplica dos números
    dividir_entre_ellos,        # Función que divide dos números
    es_o_impar,                 # Función que determina si un número es par o impar
    que_numero_es_mayor,        # Función que compara dos números y dice cuál es mayor
    promedio                    # Función que calcula el promedio de dos números
) #type:ignore

# ===================================================================
# ENTRADA DE DATOS DEL USUARIO
# ===================================================================

# Pido al usuario el primer número
# int() convierte lo que ingresa el usuario (string) a número entero
a = int(input('Introduzca la variable'))   # Ejemplo: usuario ingresa "5" → a = 5

# Pido al usuario el segundo número
b = int(input('Introduzca la variable'))   # Ejemplo: usuario ingresa "3" → b = 3

# ===================================================================
# FORMA DE MÓDULO (COMENTADA - NO SE EJECUTA)
# ===================================================================
# Esta forma es la que usaríamos si solo hubiéramos hecho "import Biblioteca"
# Sin el "from", habría que poner "Biblioteca." antes de cada función

# Biblioteca.que_numero_es_mayor(a,b)        # Compara a y b
# Biblioteca.suma_entre_ellos(a,b)           # Suma a + b
# Biblioteca.resta_entre_ellos(a,b)          # Resta a - b
# Biblioteca.multiplicacion_entre_ellos(a,b) # Multiplica a * b
# Biblioteca.dividir_entre_llos(a,b)         # Divide a / b
# Biblioteca.es_o_impar(a)                   # Verifica si a es par o impar
# Biblioteca.mostrar_promedios(a,b)          # Muestra el promedio

# ===================================================================
# FORMA DIRECTA (SE EJECUTA)
# ===================================================================
# Como usamos "from Biblioteca import ...", podemos llamar a las funciones
# directamente sin poner "Biblioteca."

que_numero_es_mayor(a, b)        # Compara a y b e imprime cuál es mayor
suma_entre_ellos(a, b)           # Suma a + b e imprime el resultado
resta_entre_ellos(a, b)          # Resta a - b e imprime el resultado
multiplicacion_entre_ellos(a, b) # Multiplica a * b e imprime el resultado
dividir_entre_ellos(a, b)        # Divide a / b e imprime el resultado
es_o_impar(a)                    # Verifica si a es par o impar e imprime
es_o_impar(b)                    # Verifica si b es par o impar e imprime
promedio(a, b)                   # Calcula (a+b)/2 e imprime el resultado

# =================================================================
# PROGRAMA: GESTOR DE PELICULAS
# =================================================================
# Este programa permite gestionar una lista de películas
# Funciones: agregar, contar, mostrar, buscar
# =================================================================

# Lista inicial con 4 películas de ejemplo
# Los índices son: 0:Flash, 1:Spider-man, 2:Superman, 3:Batman
lista_de_peliculas = ['Flash', 'Spider-man', 'Superman', 'Batman']

# ------------------------------------------------------------
# FUNCIÓN 1: agregar_pelicula()
# ------------------------------------------------------------
# Propósito: Agrega una nueva película al final de la lista
# Parámetros:
    #   - lista: la lista de películas (se modifica directamente)
    #   - pelicula: el nombre de la película a agregar
def agregar_pelicula(lista_de_peliculas, pelicula_nueva):
    lista_de_peliculas.append(pelicula_nueva)

    # ------------------------------------------------------------
    # FUNCIÓN 2: cantidad_peliculas()
    # ------------------------------------------------------------
    # Propósito: Devuelve cuántas películas hay en la lista
    # Parámetros:
        #   - lista: la lista de películas
        # Retorna: la longitud de la lista (número de elementos)
def cantidad_peliculas(lista_de_peliculas):
    cantidad = len(lista_de_peliculas)  # len() devuelve la cantidad de elementos
    return cantidad  # Devuelve el número (ej: 4)

# ------------------------------------------------------------
# FUNCIÓN 3: mostrar_pelicula()
# ------------------------------------------------------------
# Propósito: Muestra todas las películas de la lista, una por línea
# Parámetros:
    #   - lista: la lista de películas
def mostrar_pelicula(lista_de_peliculas):
    for elemento in lista_de_peliculas:  # Recorro cada elemento de la lista
        print(elemento)         # Imprimo el nombre de la película

        # ------------------------------------------------------------
        # FUNCIÓN 4: buscar_pelicula()
        # ------------------------------------------------------------
        # Propósito: Busca una película en la lista por su nombre
        # Parámetros:
            #   - lista: la lista de películas
            #   - nombre_de_pelicula: el nombre a buscar
def buscar_pelicula(lista_de_peliculas, nombre_de_pelicula):
    if nombre_de_pelicula in lista_de_peliculas:
        posicion_de_pelicula = lista_de_peliculas.index(nombre_de_pelicula)
        print(f"'{nombre_de_pelicula}' está en la posición {posicion_de_pelicula}")
    else:
        print('No está en la lista. Intente de nuevo!')

        # ------------------------------------------------------------
        # BUCLE PRINCIPAL (MENU)
        # ------------------------------------------------------------
        # Este bucle se ejecuta hasta que el usuario elija la opción 5 (Salir)

        while True:
            # Muestro el menú de opciones
            print("\n" + "=" * 10)
            print("MENU DE SELECTOR DE PELICULAS")
            print("=" * 10)
            print("1. AGREGAR PELICULA")
            print("2. CANTIDAD DE PELICULAS")
            print("3. MOSTRAR PELICULAS")
            print("4. BUSCAR PELICULA")
            print("5. SALIR")
            print("-" * 10)

            opcion = int(input("Indique la opcion: "))  # Pido la opción al usuario

            # OPCION 1: Agregar película
            if opcion == 1:
                pelicula_agregar = input("Escribir pelicula: ")  # Pido el nombre
                agregar_pelicula(lista_de_peliculas, pelicula_agregar)

                # OPCION 2: Mostrar cantidad de películas
            elif opcion == 2:
                total = cantidad_peliculas(lista_de_peliculas)  # Guardo lo que devuelve
                print(f"Hay {total} peliculas en la lista")

                # OPCION 3: Mostrar todas las películas
            elif opcion == 3:
                mostrar_pelicula(lista_de_peliculas)

                # OPCION 4: Buscar una película
            elif opcion == 4:
                titulo = input("Nombre de la pelicula a buscar: ")
                buscar_pelicula(lista_de_peliculas, titulo)

                # OPCION 5: Salir del programa
            elif opcion == 5:
                print("Selecciono salir. Adios!")
                break  # break sale del bucle while True

            # Opción inválida
            else:
                print("Opcion no valida. Ingrese un numero del 1 al 5")