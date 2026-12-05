##Listas
#Actividad hacer una lista
frutas = ['Manzana','Banana','Pera','Kiwi','Naranja']
for fruta in frutas:
    print(fruta)
#Esto muestras todas las frutas de la lista
#Funciones de las listas
#.append() esto agrega al final un nuevo elemento a la lista
#.insert() esto inserta un elemento en algun lado
#.remove() remueve un elemento en especifico
#pop quita el ultimo elemento 

Nom = [] # Notar que curioso que es una Lista vacia
V = input('Ingrese nombres')
Nom.append(V)
for i in Nom:
    print(i)
#Actividad otras listas con mas cosas
EDAD      = []
NOMBRE    = []    
APELLIDOS = []
cont = 0
while cont == 0:
    U = input('Introduzca un nombre')
    Y = input('Introduza un apellido')
    Z = input('Introduza una edad')
    NOMBRE.append(U)
    APELLIDOS.append(Y)
    EDAD.append(Z)

    for variable in NOMBRE:
        print('Tu nombre es:',variable)
    for variable in APELLIDOS:
        print('Tu apellido es:',variable)
    for variable in EDAD:
        print('Tu edad es:', variable)
    cont = cont + 1## Dentro del while para que funcione o sino se rompe
#Actividad dos: crear un for para pares y impares
par= []
impar=[]
contador = 0
while contador ==0:
    numero = int(input('ingrese numero'))
    if numero %2==0:
        print('Es par')
        par.append(numero)
        contador = contador + 1#asi se le suma uno a la variable numero
    else:
        print('Es impar')
        impar.append(numero)
        contador = contador + 1#asi se le suma uno a la variable numero
    for numero in par:
        print(numero)
    for numero in impar:
        print(numero)
        
