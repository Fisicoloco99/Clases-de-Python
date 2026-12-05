# Defino la funcion que verifica si un numero es par o impar
def es_o_impar(numero):
    # Si el resto de dividir el numero por 2 es igual a 0, es par
    if numero % 2 == 0:
        print('Es par')  # Muestro que es par
    else:
        print('Es impar')  # Muestro que es impar

# Pido al usuario que ingrese un numero y lo convierto a entero
numero = int(input('Introduzca un numero'))

# Llamo a la funcion y le paso el numero ingresado
pares_o_impares = es_o_impar(numero)
#####################################################
# Defino la funcion que verifica si una persona es mayor o menor de edad
def es_mayor_de_edad(edad):
    # Si la edad es mayor o igual a 18, es mayor de edad
    if edad >= 18:
        print('Es mayor de edad')  # Muestro que es mayor
    else:
        print('Es menor de edad')  # Muestro que es menor

# Pido al usuario que ingrese su edad y la convierto a entero
edad = int(input('Introduzca su edad'))

# Llamo a la funcion y le paso la edad ingresada
edades = es_mayor_de_edad(edad)
######################################################
# Defino la funcion que compara dos numeros y dice cual es mayor
def que_numero_es_mayor(numero1, numero2):
    # Si el primer numero es mayor que el segundo
    if numero1 > numero2:
        print('El numero1 es mayor a numero2')  # Muestro que el primero es mayor
    else:
        print('El numero2 es mayor que numero1')  # Muestro que el segundo es mayor

# Pido al usuario el primer numero y lo convierto a entero
variable1 = int(input('Introduzca un numero'))

# Pido al usuario el segundo numero y lo convierto a entero
variable2 = int(input('Introduzca un numero'))

# Llamo a la funcion y le paso los dos numeros
mayor_o_menor = que_numero_es_mayor(variable1, variable2)
########################################################
# Creo una lista vacía llamada lista2 
lista2 = []

# Defino la funcion que verifica si la lista tiene mas o menos de 6 elementos
def la_lista_es_mayor_a_6(lista2):
    # Si la cantidad de elementos de la lista es mayor a 6
    if len(lista2) > 6:
        print('La lista es mayor a 6')  # Muestro que la lista tiene mas de 6
    else:
        print('La lista es menor a 6')  # Muestro que la lista tiene menos de 6

# Creo otra lista vacía llamada lista_a_prueba
lista_a_prueba = [1,2,3,4,5,6,7]
lista01 = [0,1,2]

# Llamo a la funcion y le paso lista_a_prueba
tamaño = la_lista_es_mayor_a_6(lista_a_prueba)
la_lista_es_mayor_a_6(lista01)
########################################################
lista=[ ]
def agregar_al_final_de_la_lista(lista,cosa_a_agregar):
    lista.append(cosa_a_agregar)
    print(lista)

listaI = [1,2,3,4,5,6,7]
cosa = str(input('Introduzca una palabra'))
agregar_cosa = agregar_al_final_de_la_lista(listaI,cosa)
#######################################################
def la_palabra_es_corta(palabra):
    # Si la cantidad de letras de la palabra es menor a 5
    if len(palabra) < 5:
        print('La palabra es corta')
    else:
        print('La palabra NO es corta')

words = input('Introduzca una palabra: ')
palabras = la_palabra_es_corta(words)
#######################################################
def suma_entre_ellos(num1,num2):
    num3 = num1 + num2
    return num3
var1 =int(input('Introduzca la variable'))
var2 =int(input('Introduzca la variable'))
print(suma_entre_ellos(var1,var2))

def resta_entre_ellos(num4,num5):
    num6 = num4 - num5
    return num6

var3 =int(input('Introduzca una variable'))
var4 =int(input('Introduzca una variable'))
restar = resta_entre_ellos(var3,var4)

def multiplicacion_entre_ellos(num7,num8):
    num9 = num7*num8
    return num9

var5=int(input('Introduzca una variable'))
var6=int(input('Introduzca una variable'))
producto = multiplicacion_entre_ellos(var5,var6)

def dividir_entre_llos(num10,num11):
    num12 = num10/num11
    return num12

var7 =int(input('Introduzca una variable'))
var8 =int(input('Introduzca una variable'))
division = dividir_entre_llos(var7,var8)
########################################