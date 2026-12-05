## Clase 16/4/2026
#------------------------------------------FUNCIONES----------------------------------------------------

# Funcion que determina si un numero es par o impar
def es_o_impar(numero):
    # Si el resto de dividir el numero por 2 es igual a 0, es par
    if numero % 2 == 0:
        print('Es par')  # Muestro que es par
    else:
        print('Es impar')  # Muestro que es impar

# Funcion que determina si una persona es mayor o menor de edad
def es_mayor_de_edad(edad):
    # Si la edad es mayor o igual a 18, es mayor de edad
    if edad >= 18:
        print('Es mayor de edad')  # Muestro que es mayor
    else:
        print('Es menor de edad')  # Muestro que es menor
    return True

# Funcion que compara dos numeros y dice cual es mayor
def que_numero_es_mayor(numero1, numero2):
    # Si el primer numero es mayor que el segundo
    if numero1 > numero2:
        print('El numero1 es mayor a numero2')  # Muestro que el primero es mayor
    else:
        print('El numero2 es mayor que numero1')  # Muestro que el segundo es mayor

# Funcion que verifica si una lista tiene mas de 6 elementos
def la_lista_es_mayor_a_6(lista2):
    # Si la cantidad de elementos de la lista es mayor a 6
    if len(lista2) > 6:
        print('La lista es mayor a 6')  # Muestro que la lista tiene mas de 6
    else:
        print('La lista es menor a 6')  # Muestro que la lista tiene menos de 6

# Funcion que agrega un elemento al final de una lista y la muestra
def agregar_al_final_de_la_lista(lista, cosa_a_agregar):
    lista.append(cosa_a_agregar)  # Agrego el elemento
    print(lista)  # Muestro la lista actualizada

# Funcion que determina si una palabra es corta (menos de 5 letras)
def la_palabra_es_corta(palabra):
    # Si la cantidad de letras de la palabra es menor a 5
    if len(palabra) < 5:
        print('La palabra es corta')
    else:
        print('La palabra NO es corta')

# Funcion que suma dos numeros y devuelve el resultado
def suma_entre_ellos(num1, num2):
    num3 = num1 + num2
    return num3

# Funcion que resta dos numeros y devuelve el resultado
def resta_entre_ellos(num4, num5):
    num6 = num4 - num5
    return num6

# Funcion que multiplica dos numeros y devuelve el resultado
def multiplicacion_entre_ellos(num7, num8):
    num9 = num7 * num8
    return num9

# Funcion que divide dos numeros y devuelve el resultado
def dividir_entre_llos(num10, num11):
    num12 = num10 / num11
    return num12

#Actividad: escribir un ejercicio en un while donde sea una lista de compra que use las funciones que creamos
#print('opcion 1 comprar el pan)
#-----------------------------MENU----------------------------------------

lista_de_compra = []  # Pido una lista vacia para agregar objetos
total = 0  # Variable bandera para guardar el importe total

while True:  # Coloco un True asi es un bucle infinito
    op = input('Introduzca una de las operaciones que desea: ')
    
    # Opcion 1: Comprar pan
    if op == '1':
        print('Ha seleccionado la opcion 1')
        print('Compro un kilo de pan')
        agregar_al_final_de_la_lista(lista_de_compra, 'pan')  # Agrego pan a la lista
        total = suma_entre_ellos(total, 2599)  # Sumo 2599 al total
    
    # Opcion 2: Comprar carne
    elif op == '2':
        print('Ha seleccionado la opcion 2')
        print('Compro un kilo de carne')
        agregar_al_final_de_la_lista(lista_de_compra, 'carne')  # Agrego carne a la lista
        total = suma_entre_ellos(total, 30000)  # Sumo 30000 al total
    
    # Opcion 3: Descuento por comprar dos kilos de carne
    elif op == '3':
        print('Ha seleccionado la opcion 3')
        print('Al comprar dos kilos de carnes se le hace un descuento del 20%')
        total = resta_entre_ellos(total, 6000)  # Resto 6000 del total
    
    # Opcion 4: Promocion de gaseosa 2x1
    elif op == '4':
        print('Ha seleccionado la opcion 4')
        print('Promocion de gaseosa de 2 X 1')
        agregar_al_final_de_la_lista(lista_de_compra, 'gaseosa,gaseosa')  # Agrego dos gaseosas
        total = suma_entre_ellos(total, 3500)  # Sumo 3500 al total
    
    # Opcion 5: Descuento o aumento segun edad
    elif op == '5':
        print('Ha seleccionado la opcion 5')
        print('Si es mayor de edad el precio de los productos se divide por 2, si es menor de edad se multiplica por 3')
        edad_del_cliente = int(input('Edad: '))  # Pido la edad del cliente
        es_mayor_de_edad(edad_del_cliente)  # Llamo a la funcion para verificar edad
        total = dividir_entre_llos(total, 2)  # Divido el total por 2
        if edad_del_cliente < 18:  # Si es menor de edad
                    total = dividir_entre_llos(total, 2)  # Divido el total por 2
        else:
            total = multiplicacion_entre_ellos(total, 3)  # Multiplico el total por 3
    
    # Opcion 6: Descuento o agregar panes segun si el total es par o impar
    elif op == '6':
        print('Ha seleccionado la opcion 6')
        print('Si el importe de sus gastos es impar, se le hace un 25% de descuento en pan. Pero si es par se le agregara dos panes y se les cobrara')
        es_o_impar(total)  # Verifico si el total es par o impar
        if total % 2  != 0:  # Si el total es impar
                total= resta_entre_ellos(total, 649.75)  # Descuento del 25% (2599/4)
        else:  # Si el total es par
            print('Que lastima es par, pues ahora se le agregaran dos kilos de pan y se le cobraran esos dos kilos de pan')
            agregar_al_final_de_la_lista(lista_de_compra, 'pan,pan')  # Agrego dos panes
            total = suma_entre_ellos(total, 5198)  # Sumo el precio de dos panes
    
    # Opcion 7: Descuento en carne segun el total
    elif op == '7':
        print('Ha seleccionado la opcion 7')
        print('Si el importe de sus gastos es mayor a $20000 se le hace un descuento de 10% en carne, sino se le multiplicara por 2 la carne')
        que_numero_es_mayor(total, 2000)  # Comparo el total con 1000
        if total > 20000:  # Si el total es mayor a 10000
            total = resta_entre_ellos(total, 3000)  # Descuento de 3000
            print('Felicitaciones! Se le hara un descuento de 10%. Siga comprando')
        else:  # Si el total es menor o igual a 10000
            total = multiplicacion_entre_ellos(total, 2)  # Duplico el total
            print('Que pena! La proxima compre mas.Muajajaja')
    
    # Opcion 8: Descuento o aumento segun el tamaño de la lista
    elif op == '8':
        print('Ha seleccionado la opcion 8')
        print('Si la lista es mayor a 6 se le hara un descuento de 10% en gaseosa. Sino se le aumentara por 4. Asi que compre! compre! compre!')
        la_lista_es_mayor_a_6(lista_de_compra)  # Verifico si la lista tiene mas de 6 elementos
        if len(lista_de_compra) > 6:  # Si la lista tiene mas de 6 elementos
            total = resta_entre_ellos(total, 350)  # Descuento de 350
            print('Felicitaciones! Se le hara el descuento! Compre! Compre! Compre mas!!!')
        else:  # Si la lista tiene 6 o menos elementos
            total = multiplicacion_entre_ellos(total, 4)  # Multiplico el total por 4
            print('Ups, se le multiplicaran los gastos, jojojo')
    
    # Opcion 9: Mostrar el importe total
    elif op == '9':
        print('Ha seleccionado la opcion 9')
        print('Su importe es:', total)
    
    # Opcion 0: Salir del menu
    elif op == '0':
        print('Cerrar menu. Adios vuelva pronto!')
        break

#---------------------------------------------------------Cajero----------------------------------------------

sueldo = 1000  # Variable para guardar el saldo inicial
opcion = ''  # Variable para guardar la opcion del cajero

while opcion != 4:  # Bucle mientras opcion sea distinto de 4
    print('1. Ver saldo')
    print('2. Depositar dinero')
    print('3. Retirar dinero')
    print('4. Interes ganado')
    print('5. Salir')

    op = int(input('Elija su opcion: '))  # Pido la opcion al usuario
    
    # Opcion 1: Ver saldo
    if op == 1:
        print('Su sueldo es de:', sueldo)
    
    # Opcion 2: Depositar dinero
    elif op == 2:
        deposito = int(input('Indique el dinero que quiere depositar: '))
        sueldo = suma_entre_ellos(sueldo, deposito)  # Sumo el deposito al sueldo
    
    # Opcion 3: Retirar dinero
    elif op == 3:
        retiro = int(input('¿Cuanto quiere retirar? '))
        sueldo = resta_entre_ellos(sueldo, retiro)  # Resto el retiro del sueldo
        que_numero_es_mayor(sueldo, retiro)  # Comparo el sueldo con el retiro
        if retiro > sueldo:  # Si quiere retirar mas de lo que tiene
            print('No puede retirar dinero')
        else:
            print('Retiro exitoso')
    
    # Opcion 4: Calcular interes ganado
    elif op == 4:
        tiempo = int(input('Ponga de cuantos dias quiere ingresar su dinero: '))
        interes_ganado = multiplicacion_entre_ellos(sueldo, tiempo) * 0.05  # Calculo el interes
        print('Su interes ganado es:', interes_ganado)
    
    # Opcion 5: Salir
    elif op == 5:
        print('Cerrar sesion. Adios!')
        break