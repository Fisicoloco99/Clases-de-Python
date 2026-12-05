#Lista
#Operaciones
#.append()
#.pop()
#.insert()
#.remove()

#for nom in nombres:
#    | print(nom)
#    | 
#  variable interna del for

#Actividad hacer un menu
# 1. Esta es la lista de comidas. Los numeros van del 0 al 6.
#    Hamburguesa = 0, Pizza = 1, Pescado = 2, etc.
menu = ['Hamburguesa', 'Pizza', 'Pescado', 'Milanesa', 'Empanadas', 'Papas fritas', 'Gaseosa']

# 2. Esta lista empieza vacia. Ahi voy a guardar lo que pide el usuario.
pedido = []

# 3. Pido el primer numero FUERA del while. Esto puede causar error si
#    el usuario pone un numero invalido, pero bueno, asi lo hice.
op = int(input('Ingrese su numero de pedido: '))

# 4. Bucle infinito. Solo se termina cuando encuentre un break.
while True:
    
    # 5. Muestro el menu como lista. No queda muy lindo pero funciona.
    print(menu)
    
    # 6. El 10 es un numero "magico". Si el usuario pone 10, pregunto si quiere seguir.
    #    Esto no esta explicado en el menu, es medio escondido.
    if op == 10:
        print('Desea hacer mas pedidos? Seleccione si o no')
        operacion = input('Seleccione la opcion valida: SI o NO: ')
        
        # 7. Si quiere seguir pidiendo...
        if operacion == 'si':
            # Muestro el menu otra vez, pero esta vez con un for para que se vea mejor
            for comida in menu:
                print('Sus opciones de pedido son:', comida)
            # Pido otro numero
            op = int(input('Ingrese su numero de pedido: '))
            # Agrego la comida elegida al pedido
            pedido.append(menu[op])
            # Calculo el total (cada comida cuesta $100)
            total = len(pedido) * 100
            print('Su pedido total es:', total)
        
        # 8. Si NO quiere seguir pidiendo...
        elif operacion == 'no':
            total = len(pedido) * 100
            print('Su pedido total es:', total)
            break   # Aca termina el programa
    
    # 9. Si el numero NO es 10, entonces es un pedido normal
    else:
        # Verifico que el numero esté entre 0 y 6
        if op >= 0 and op < len(menu):
            pedido.append(menu[op])
            print('Tu pedido es:', pedido)
            # Pido el siguiente numero
            op = int(input('Ingrese su numero de pedido: '))
        else:
            # Si el numero es invalido (ej: 8, 9, -1, etc.)
            print('Numero invalido')
            op = int(input('Ingrese su numero de pedido: '))
#AActividad: Otro codigo mal hecho, detectar los errores:
estudiantes = ["Ana", "Luis", "Pedro", "Marta"
print("Lista inicial:", estudiantes)
estudiantes.append("Carlos"
print("Después de agregar:", estudiantes)
estudiantes.remove["Luis"]
print("Después de eliminar:", estudiantes)
print("Primer estudiante:", estudiantes[1])
estudiantes(2) = "Sofía"
print("Lista modificada:", estudiantes)
for i in range(len(estudiantes))
    print("Estudiante:", estudiantes[i])
if "Ana" in estudiantes
print("Ana está en la lista")
estudiantes.sort
print("Lista ordenada:", estudiantes)
print("Cantidad:", len(estudiantes)
print(estudiantes[10])

#Codigo corregido
estudiantes = ["Ana", "Luis", "Pedro", "Marta"]
print("Lista inicial:", estudiantes)
estudiantes.append("Carlos")
print("Después de agregar:", estudiantes)
estudiantes.remove("Luis")
print("Después de eliminar:", estudiantes)
print("Primer estudiante:", estudiantes[0])
estudiantes[2] = "Sofía"
print("Lista modificada:", estudiantes)
for i in range(len(estudiantes)):
    print("Estudiante:", estudiantes[i])
    if "Ana" in estudiantes:
    print("Ana está en la lista")
    
estudiantes.sort()
print("Lista ordenada:", estudiantes)
print("Cantidad:", len(estudiantes))
print(estudiantes[3])












