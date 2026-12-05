# FOR
#No se fuerza como el While, el For es autonomo. O sea, no hay que ponerle una condicion para que funcione o ponerle una condicion par que se cumpla
# for i  range (1,11):
# |   |    |    |  |
# |   |    |    |  punto final, donde se termina, pero termina antes, o sea, en el 10.
# |   |    |    |     
# |   |    |   punto de inicio o principio, de donde empiezo
# |   |    |
# |   |    rango
# |   |
# | contador( es una variable interna, no se toca)
# |
# funcion

## for pan in range(5):
#        |      |
#        |      |
#        |      aca en este caso , repite la palabra, basicamente eso le pedimos.
#        |
#       puede ser cualquier variable, mientras no sean las palabras reservadas todo bien.
#Actividad 1
palabra ='hola'
contador = 0
for letra in palabra:
    contador = contador + 1 #OJO!! aca lo que se quiere es que se empiece del h, por eso se pide esto, porque si le pongo asi nomas ,empieza de la comilla que seria el elemento 0 y eso esta mal.
print(contador) #aca lo que se le pidio al for es que imprima la palabra hola letra por letra
#Actividad 2:Hacer un programa que nos pida 5 veces frutas
for fruta in range(5):
    fruta=input('Ingrese frutas')
    print(fruta)
# Teoria:Variables auxiliares

numero = int(input('Ingrese un numero'))
for i in range(1,11):
    i = i*numero
    print(i)
# Mismo for pero mejor usando variables auxiliares
numero1 = int(input('Ingrese un numero'))
for i in range (1,11):
    o = i
    o= o*numero1 #aca sobreescrio la variable, se pisa y queda el resultado de la multiplicacion
    print(o)

#Actividad: indique los numeros pares e impares usando for
for i in range(1,11):
    if i %2 ==0:
        print('Es par',i)
    else:
        print('Es impar',i)
#Actividad hacer que indique mayor o menores y par e impar
for numero3 in range(-10,11):
    if numero3 >= 0 and numero3 %2== 0:
        print('Es positivo y par',numero3)
    elif numero3 <0 and numero3%2 ==0:
        print('Es negativo e impar',numero3)
    elif numero3 >= 0 and numero3 %2 !=0:
        print('Es positivo e impar',numero3)
    elif numero3 <0 and numero3 %2 !=0:
        print('Es negativo e impar',numero3)

##Otro parecido es el siguiente 
variable = input('Ingrese un numero')
for numero4 in range(5):
    if int(variable) %2 == 0:
        print( 'Es un numero par',variable)
    elif int(variable) %2 !=0:
        print('Es un numero impar',variable)
    else:
        print('Es un numero , no una palabra!')
        