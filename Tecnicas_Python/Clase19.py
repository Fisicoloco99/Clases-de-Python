#Depuracion/Correcion de codigo 
#Codigo mal hecho
def mostrar_menu():
    print("===== ESCUELA =====")
    print("1. Ver alumnos")
    print("2. Agregar alumno")
    print("3. Agregar nota")
    print("4. Ver promedios")
    print("5. Salir")


def mostrar_alumnos(alumnos):
    print("LISTA DE ALUMNOS")

    for i in range(len(alumnos)):
        print(str(i) + ". " + str(alumnos))


def agregar_alumno(alumnos, notas):
    nombre = input("Nombre del alumno: ")

    alumnos.append(nombre)
    notas[nombre] = 0

    print("Alumno agregado")


def agregar_nota(alumnos, notas):
    nombre = input("Alumno: ")
    if nombre in alumnos:
        nota = float(input("Nota: "))
        notas[nombre].append(nota)
        print("Nota agregada")
    else:
        print("Alumno inexistente")


def mostrar_promedios(notas,alumnos):

    for alumnos in notas:

        suma = 0

        for notas in notas[alumnos]:
            suma = suma + notas

        promedio = suma / len(notas)

        print(alumnos + " promedio: " + promedio)


alumnos = ["Ana", "Luis", "Marta"]

notas = {
    "Ana": [8, 9],
    "Luis": [10, 7],
    "Marta": [6, 8]
}

opcion = 0

while opcion != 5:

    mostrar_menu()

    opcion = input("Seleccione: ")

    if opcion == "1":
        mostrar_alumnos(alumnos)

    elif opcion == "2":
        agregar_alumno(alumnos, notas)

    elif opcion == "3":
        agregar_nota(alumnos, notas)

    elif opcion == "4":
        mostrar_promedios(notas,alumnos)

    elif opcion == "5":
        print("Cerrando sistema")
        break
    else:
        print("Opcion invalida")

#---------------------------------Codigo Corregido-----------------------------
def mostrar_menu():
    print("===== ESCUELA =====")
    print("1. Ver alumnos")
    print("2. Agregar alumno")
    print("3. Agregar nota")
    print("4. Ver promedios")
    print("5. Salir")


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


alumnos = ["Ana", "Luis", "Marta"]

notas = {
    "Ana": [8, 9],
    "Luis": [10, 7],
    "Marta": [6, 8]
}

opcion = 0

while opcion != 5:

    mostrar_menu()

    opcion = int(input("Seleccione: "))

    if opcion == 1:
        mostrar_alumnos(alumnos)

    elif opcion == 2:
        agregar_alumno(alumnos, notas)

    elif opcion == 3:
        agregar_nota(alumnos, notas)

    elif opcion == 4:
        mostrar_promedios(notas)

    elif opcion == 5:
        print("Cerrando sistema")

    else:
        print("Opcion invalida")