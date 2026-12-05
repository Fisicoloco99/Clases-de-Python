#CLASE 2

# Variables  = obj,num,bool,string
#numeros y strings

#num = 
num1 = 10
num2 = 20
num3 = num1 + num2
print( num3)
#OPERACIONES
num4 = input('Ingrese un numero:')
num5 = input('Ingrese un numero:')
num6 = int(num4) + int(num5)
print(f'El resultado de la suma:',num6)

#VERSION 2
num7 = int(input('Ingrese su numero:'))
num8 = int(input('Ingrese su numero:'))
num9 = num7 + num8
print(f'El resultado de la suma:', num9)

# IF
#Calculadora con IF

#num10 =  int(input('Ingrese un numero:'))
#num11 = int(input('Ingrese un numero'))
#num12 = num10 + num11
#num13 =  num10 - num11
#num14 =  num10 * num11
#num15 = num10 / num11

#print('El resultado de la suma es:',num12)
#print('El resultado de la resta es:',num13)
#print('EL resltado de la multiplicacion es',num14)
#print('El resultado de la division es:',num15)


#Con IF

op = input('Ingrese el simbolo de la operacion que desea usar')
if op == '+':
    num17 =  int(input('Ingrese un numero:'))
    num18 = int(input('Ingrese un numero'))
    num20 = num17 + num18
    print('El resultado de la suma es:',num20)
elif op == ' -':
    num17 = int(input('Ingrese un numero:'))
    num18 = int(input('Ingrese un numero'))
    num21 = num18 - num17
    print('El resultado de la resta es:',num21)
    if num21 <0:
        print('No se puede, vuelva a usar otros numeros')
elif op == '*':
    num17 =  int(input('Ingrese un numero:'))
    num18 = int(input('Ingrese un numero'))
    num22=  num17 * num18
    print('EL resltado de la multiplicacion es',num22)
elif op == '/':
    num17 =  int(input('Ingrese un numero:'))
    num18 = int(input('Ingrese un numero'))
    num23 = num18 / num17
    print('El resultado de la division es:',num23)
else:
    print('Operacion invalida')

#Actividad 1:definir si es un numero par o impar}

num16 = int(input('Ingrese un numero:'))
if num16 %2 ==0:
    print('Es un numero par',num16)
elif num16 %2 != 0:
    print('Es impar',num16)
else:
    print('Mal, ingrese un numero')

#Actividad 2: edades
#VERSION 1
edad1 = int(input('Ingrese su edad'))
if edad1 >= 18:
    print('Es mayor de edad')
else:
    print('Es menor de edad')
#VERSION 2
nombre = str(input('ingrese un nombre:'))
año_de_nacimiento = int(input('ingrese el año de nacimiento'))
edad2 = 2026 - año_de_nacimiento
if edad2 >=18:
    print(nombre + "tiene" + str(edad2))
else:
    print(nombre + "tiene" + str(edad2))