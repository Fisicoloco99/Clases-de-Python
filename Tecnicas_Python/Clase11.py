# ------------------------------------------------------------
# EJEMPLO DE FUNCIÓN IMPURA
# ------------------------------------------------------------
# Una función impura es aquella que produce efectos secundarios,
# como imprimir en pantalla, modificar variables globales, etc.
def salud(nombre):
    # Esta función NO retorna un valor, solo imprime (efecto secundario)
    print('Hola', nombre)  # Imprime "Hola" seguido del nombre recibido

# ------------------------------------------------------------
# EJEMPLO DE FUNCIÓN PURA
# ------------------------------------------------------------
# Una función pura NO tiene efectos secundarios y SIEMPRE retorna
# el mismo resultado para los mismos argumentos.
def saludo(nombre):
    # Esta función retorna un string sin imprimir nada
    return 'Hola ' + nombre  # Concatena "Hola " con el nombre y lo devuelve

# Llamamos a la función pura e imprimimos su resultado
print(saludo("Juan"))  # Salida: Hola Juan

# ------------------------------------------------------------
# FUNCIÓN DE SUMA (IMPRURA)
# ------------------------------------------------------------
def suma(num1, num2):
    # Recibe dos números, los suma y guarda el resultado en num3
    num3 = num1 + num2
    # Imprime el resultado (efecto secundario, no retorna nada)
    print('el resultado es:', num3)

# Llamamos a la función suma con diferentes valores
res = suma(20, 3)           # Imprime: el resultado es: 23
des = suma(23, 23)          # Imprime: el resultado es: 46
mes = suma(321123131313132, 323131231231231312)  # Imprime suma de números grandes

# NOTA: res, des y mes valdrán None porque suma no retorna nada

# ------------------------------------------------------------
# FUNCIÓN DE RESTA
# ------------------------------------------------------------
def resta(num4, num5):
    # Recibe dos números, los resta y guarda el resultado en num6
    num6 = num4 - num5
    # Imprime el resultado de la resta
    print('El resultado de la resta es:', num6)

# Solicitamos dos números al usuario (input devuelve string, int() convierte a entero)
var1 = int(input('Introduzca una variable: '))  # Primer número
var2 = int(input('Introduzca una variable: '))  # Segundo número

# Llamamos a la función resta con los números ingresados
restar = resta(var1, var2)  # Imprime el resultado, restar será None

# ------------------------------------------------------------
# FUNCIÓN DE MULTIPLICACIÓN
# ------------------------------------------------------------
def multiplicacion(num8, num7):
    # Recibe dos números, los multiplica y guarda el resultado en num9
    num9 = num7 * num8
    # Imprime el resultado de la multiplicación
    print('El resultado de la multiplicacion:', num9)

# Solicitamos otros dos números al usuario
var3 = int(input('Introduzca una variable: '))
var4 = int(input('Introduzca una variable: '))

# Llamamos a la función multiplicación
producto = multiplicacion(var3, var4)  # Imprime el resultado, producto será None

# ------------------------------------------------------------
# FUNCIÓN DE DIVISIÓN
# ------------------------------------------------------------
def division(num10, num11):
    # Recibe dos números, los divide y guarda el resultado en num12
    num12 = num10 / num11  # NOTA: si num11 es 0, dará error (división entre cero)
    # Imprime el resultado de la división
    print('el resultado de la division es:', num12)

# Solicitamos los dos últimos números
var5 = int(input('Introduzca una variable: '))
var6 = int(input('Introduzca una variable: '))

# Llamamos a la función división
dividir = division(var5, var6)  # Imprime el resultado, dividir será None
# ------------------------------------------------------------
# PROGRAMA: CALCULADORA BÁSICA
# ------------------------------------------------------------
# Este programa permite al usuario elegir una operación
# (+, -, *, /) y luego realiza el cálculo correspondiente.

# ------------------------------------------------------------
# DEFINICIÓN DE LAS FUNCIONES (TODAS SON IMPURAS)
# ------------------------------------------------------------

# Función para sumar dos números
def suma(num1, num2):
    num3 = num1 + num2          # Realiza la suma
    print('el resultado es:', num3)  # Muestra el resultado

# Función para restar dos números
def resta(num4, num5):
    num6 = num4 - num5          # Realiza la resta
    print('El resultado de la resta es:', num6)  # Muestra el resultado

# Función para multiplicar dos números
def multiplicacion(num8, num7):
    num9 = num7 * num8          # Realiza la multiplicación
    print('El resultado de la multiplicacion:', num9)  # Muestra el resultado

# Función para dividir dos números
def division(num10, num11):
    num12 = num10 / num11       # Realiza la división
    print('el resultado de la división es:', num12)  # Muestra el resultado
# Solicitamos al usuario que ingrese la operación deseada
op = str(input('Ingrese su operación (+, -, *, /): '))

# Bucle infinito (se ejecuta hasta que encuentre un 'break')
while True:
    
    # Caso: SUMA
    if op == '+':
        def suma(num1,num2):
            num3 = num1 + num2
            print('El resultado de la suma es:',num3)
        #Invoco la funcion
        numero1 = int(input('Introduzca una variable: '))  # Primer número
        numero2 = int(input('Introduzca una variable: '))  # Segundo número
        adicion =suma(numero1, numero2)  # Llamamos a la función suma
        break  # Salimos del bucle (termina el programa)
         # Caso: RESTA
    elif op == '-':
        def resta(num4,num5):
            num6 = num4 - num5
            print('El resultado de la resta es:',num6)
            #Invoco la funcion
            numero3 = int(input('Introduzca una variable: '))
            numero4 = int(input('Introduzca una variable: '))
            restar = resta(numero3,numero4)  # restar será None (la función no retorna nada)
            break
    
        # Caso: MULTIPLICACIÓN
    elif op == '*':
        def multiplicacion(num7,num8):
            num9 = num7*num8
            print('El resultado de la multiplicacion es:',num9)
        #Invoco la funcion
        numero5 = int(input('Introduzca una variable: '))
        numero6 = int(input('Introduzca una variable: '))
        producto = multiplicacion(numero5, numero6)  # producto será None
        break
    
        # Caso: DIVISIÓN
    elif op == '/':
        def division(num10,num11):
            num12 = num10/num11
            print('El resultado de la multiplicacion es:',num12)
        #Invoco la funcion
        numero7 = int(input('Introduzca una variable: '))
        numero8 = int(input('Introduzca una variable: '))
        dividir = division(numero7, numero8)  # dividir será None
        break
    
        # Caso: OPERACIÓN INVÁLIDA
    else:
        print('operacion invalida')  # Mensaje de error
        # Aquí podrías pedir de nuevo la operación, pero el bucle se repite
        # ¡OJO! Si no se cambia 'op', esto se repetirá infinitamente
        op = str(input('Ingrese su operación (+, -, *, /): '))  # Solución: pedir de nuevo
# LISTA DE SUPERMERCADO

total = 0  # Variable para guardar el precio del producto
op = ''    # Variable para guardar la opcion que elige el usuario

# Funcion para la coca-cola
def coca_cola(valor):
    print('Compra una coca de',valor)  # Muestra que compro una coca
    return valor  # Devuelve el precio

# Funcion para la pepsi
def pepsi(valor):
    print('Compra una Pepsi',valor)  # Muestra que compro una pepsi
    return valor  # Devuelve el precio

# Funcion para la leche
def leche(valor):
    print('Compra un sachet de leche',valor)  # Muestra que compro leche
    return valor  # Devuelve el precio

# Funcion para la carne
def carne(valor):
    print('Compra un kilo de carne',valor)  # Muestra que compro carne
    return valor  # Devuelve el precio

# Funcion para el pan
def pan(valor):
    print('Compra un kilo de pan',valor)  # Muestra que compro pan
    return valor  # Devuelve el precio

# Bucle while que se repite mientras op sea distinto de 6
while True:
    # Muestro el menu de opciones
    print('coca-cola')
    print('pepsi')
    print('leche')
    print('carne')
    print('pan')
    print('total')

    # Pido al usuario que elija un producto
    op = input('Elija un producto')

    # Si elige coca-cola
    if op == 'coca-cola':
        total = total + 3500
        print(total)
    # Si elige pepsi
    elif op == 'pepsi':
        total = total + 4000
        print(total)
    # Si elige leche
    elif op == 'leche':
        total = total + 3000
        print(total)
    # Si elige carne
    elif op == 'carne':
        total = total + 15000
        print(total)
    # Si elige pan
    elif op == 'pan':
        total = total + 2000
        print(total)
    elif op == 'total':
        print('Su importe es:', total)
    # Si no elige ninguna opcion valida
    else:
        print('Operacion invalida')