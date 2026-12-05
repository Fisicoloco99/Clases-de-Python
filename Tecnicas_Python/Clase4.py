## Programa
# La idea es hacer un menu que nos imprima cada uno de los programas asi no hago uno por uno y selecciono el que quiero, obviamente tengo que usar if, while, elif y demas

total = 1

while total < 3:
    print('Usted selecciono problema 1')
    print('Usted selecciono problema 2')
    print('Usted selecciono problema 3')
    print('Usted selecciono la opcion 0')

    op = input('Seleccione su operacion: ')

    if op == '1':
        nombre = input('¿Cual es tu nombre? ')
        print('Hola', nombre)
    elif op == '2':
        num1 = int(input('Ingrese numero: '))
        num2 = int(input('Ingrese numero: '))
        print('Suma:', num2 + num1)
        print('Resta:', num2 - num1)
        print('Multiplicacion:', num2 * num1)
        print('Division:', num2 / num1)
    elif op == '3':
        año_de_nacimiento = int(input('Ingrese su año de nacimiento: '))
        edad = 2026 - año_de_nacimiento
        print('Su edad es:', edad)
    elif op == '0':
        print('¡Hasta luego!')
        break
    else:
        print('Opción inválida.')
        total = total + 1
        print('Intentos restantes:', 3 - total)

if total == 3:
    print('Demasiados intentos inválidos. Programa finalizado.')