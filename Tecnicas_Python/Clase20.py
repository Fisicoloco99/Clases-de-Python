#Codigo con mas funciones que nos pidio el profe de tarea
#1) Eliminar alumno,2)Mejor promedio, 3)Peor promedio, 4)Modificar 
def mostrar_menu():
    print("===== ESCUELA =====")
    print("1. Ver alumnos")
    print("2. Agregar alumno")
    print("3. Agregar nota")
    print("4. Ver promedios")
    print("5.Eliminar la persona")
    print("6.Mayor promedio")
    print("7.Modificar")
    print("8.Peor promedio")
    print("9. Salir")
def mostrar_alumnos(alumnos):
    print("LISTA DE ALUMNOS")

    for i in range(len(alumnos)):
        print(str(i) + ". " + alumnos[i])
def agregar_alumno(alumnos, notas):
    nombre = input("Nombre del alumno: ")

    alumnos.append(nombre)
    notas[nombre] = []
    print("Alumno agregado")
def agregar_nota(alumnos, notas):
    nombre = input("Alumno: ")
    if nombre in alumnos:
        nota = int(input("Nota: "))
        notas[nombre].append(nota)
        print("Nota agregada")
    else:
        print("Alumno inexistente")
def mostrar_promedios(notas):
    for alumno in notas:
        suma = 0
        for nota in notas[alumno]:
            suma = suma + nota
        if len(notas[alumno]) > 0:
            promedio = suma / len(notas[alumno])
        else:
            promedio = 0
        print(alumno + " promedio: " + str(promedio))
def eliminar_alumnos(alumnos, notas):
    name = input('Nombre del alumno a eliminar: ')
    if name in alumnos:
        alumnos.remove(name)  # Elimina el nombre de la lista de alumnos
        if name in notas:     # Verifica si el alumno tiene notas en el diccionario
            del notas[name]   # Elimina la entrada del alumno del diccionario de notas
        print(f'Alumno {name} y sus notas eliminados exitosamente.')
    else:
        print(f'El alumno {name} no se encuentra en la lista.')
def mayor_promedio(alumnos,notas):
    promedio_aux = 0
    suma = 0
    for alumno in notas:
        for nota in notas[alumno]:
            suma = suma + nota
        promedio = suma / len(notas[alumno])
        if  promedio>promedio_aux:
            promedio_aux = promedio
    return int(promedio)
def modificar(alumnos,notas):
    nombre = input('Introducir nombre')
    if nombre in alumnos:
        print(notas[nombre])
        posion = input('Ingrese la posicion que quiere guardar')
        nueva_nota = int(input('Introducir nota que quiere guardar'))
        notas[nombre] = nueva_nota
    return notas
def peor_promedio(alumnos,notas):
    suma = 0
    promedio_min = 100
    for alumno in notas:
        for nota in notas[alumno]:
            suma = suma + nota
        promedio = suma / len(notas[alumno])
        if  promedio<promedio_min:
            promedio_min = promedio
    return int(promedio)


# Inicialización de datos: una lista de nombres de alumnos.
alumnos = ["Ana", "Luis", "Marta"]

# Inicialización de datos: un diccionario de notas donde la clave es el nombre
# del alumno y el valor es una lista de sus notas.
notas = {
    "Ana": [8, 9],
    "Luis": [10, 7],
    "Marta": [6, 8]
}

while opcion != 9:
    mostrar_menu() # Muestra el menú de opciones al usuario.

    # Solicita al usuario que seleccione una opción y la convierte a entero.
    # **MEJORA**: Sería bueno añadir un 'try-except' para manejar entradas no numéricas.
    opcion = int(input("Seleccione: "))

    # Estructura condicional para ejecutar la función correspondiente a la opción elegida.
    if opcion == 1:
        mostrar_alumnos(alumnos) # Llama a la función para mostrar los alumnos.
    elif opcion == 2:
        agregar_alumno(alumnos, notas) # Llama a la función para agregar un alumno.
    elif opcion == 3:
        agregar_nota(alumnos, notas) # Llama a la función para agregar una nota.
    elif opcion == 4:
        mostrar_promedios(notas) # Llama a la función para mostrar los promedios.
    elif opcion == 5:
        # **ERROR AQUÍ**: 'print(resultado5)' imprimirá 'None' porque la función 'eliminar_alumnos' no devuelve un valor explícito.
        resultado5 = eliminar_alumnos(alumnos,notas) # Llama a la función para eliminar un alumno.
        print(resultado5)
    elif opcion == 6:
        # **ERROR AQUÍ**: 'print(resultado6)' imprimirá el promedio del último alumno debido al error en 'mayor_promedio'.
        resultado6 = mayor_promedio(alumnos,notas) # Llama a la función para obtener el mayor promedio.
        print(resultado6)
    elif opcion == 7:
        # **ERROR AQUÍ**: 'print(resultado7)' imprimirá el diccionario 'notas' completo, pero la modificación no se realizó correctamente en la función.
        resultado7 =modificar(alumnos,notas) # Llama a la función para modificar notas.
        print(resultado7)
    elif opcion == 8:
        # **ERROR AQUÍ**: 'print(resultado8)' imprimirá el promedio mínimo incorrecto debido al error en 'peor_promedio'.
        resultado8 = peor_promedio(alumnos,notas) # Llama a la función para obtener el peor promedio.
        print(resultado8)
    elif opcion == 9:
        print("Cerrando sistema") # Mensaje de despedida.
    else:
        print("Opcion invalida") # Mensaje para opciones no válidas.

###Juego del ahorcado
#dos funciones, una que elige palabras y una jugar, usar for,randint, while, la funcion jugar, recorrer letra  y numero de intentos son 6, jugar :impura y funcion palabra : pura

import random
import string
lista = ['Entropía','Algoritmo','Clementina','Criollo','Pabellón','Sinergia','Binario','Vórtice','Matriz','Zenit']
#Definiciones 
def elige_palabra(lista): #Aca hago que la funcion tenga como variable la lista
    CPU =  random.choice (lista)
    for word in lista:
        palabra_secreta = CPU
    return True
jugador = input('Escriba una palabra').lower()
print(jugador)