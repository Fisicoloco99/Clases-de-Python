#Deteccion de errores en el codigo o Depuracion

notas = {}
cantidad = imput("¿Cuántas notas quieres ingresar? ")

for i in range(cantidad):
    nota = imput("Ingresa una nota: ")
    notas.appned(nota)

suma = 0

for n in notas:
    suma = suma + n

    promedio = notas / len(suma)

    print("Promedio:", promedio)

aprobados = 0

i = 0
while i == len(notas):
    if notas[i] >= 6
        aprobados = aprobados + 1
    i + 1

print("Aprobados:", aprobados)

if arpobados => 6:
    print("Buen rendimiento")
else:
    print("Mal rendimiento")

#Codigo corregido
suma = 0
i = 0
notas = [ ]
cantidad = input('¿Cuantas notas quiere ingresar?')

for i in range(cantidad):
    nota =int(input('Ingrese su nota'))
    notas.append(nota)

for n in notas:
    promedio = suma/len(notas)# aca para decir el promedio de las notas y ver cuanto da
    print('El promedio es:', promedio)
while i ==0:
    if notas[i]>6:
        aprobados = aprobados + 1
        i + 1
        print('Aprobados'+str(aprobados))

if promedio >= 6:
    print('Buen rendimiento')
else:
    print('Mal rendimiento')
#Actividad 2: Otro codigo mal hecho
saldo = 1000
opcion = ""

while opcion != 4:
    print("1. Ver saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir")
    opcion = imput("Elegí una opción: ")

    if opcion = 1:
        print("Tu saldo es:", saldo)

    elif opcion = 2:
        deposito = imput("Cuánto querés depositar: ")
        saldo = saldo - deposito
        print("Depósito exitoso")

    elif opcion = 3:
        retiro = imput("Cuánto querés retirar: ")
        if retiro < saldo:
            print("No tenés suficiente dinero")
        else:
            saldo = saldo + retiro
            print("Retiro exitoso")

    elif opcion = 4:
        print("Gracias por usar el cajero")

    else:
        print("Opción inválida")
    
##Codigo corregido
saldo = 1000
opcion = ""

while opcion != 4:
    print("1. Ver saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir")
    opcion = int(input("Elegí una opción: "))

    if opcion == 1:
        print("Tu saldo es:", saldo)

    elif opcion == 2:
        deposito = input("Cuánto querés depositar: ")
        saldo = saldo + deposito
        print("Depósito exitoso")
    elif opcion == 3:
        retiro = input("Cuánto querés retirar: ")
        if retiro > saldo:
            print("No tenés suficiente dinero")
        else:
            saldo = retiro + saldo
            print("Retiro exitoso")

    elif opcion == 4:
        print("Gracias por usar el cajero")

    else:
        print("Opción inválida")