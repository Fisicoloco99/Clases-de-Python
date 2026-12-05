# Alumnos
class Alumno:
    def __init__(self,nombre,apellido,DNI,legajo,fecha_de_nacimiento):
        self.nombre = nombre
        self.apellido = apellido
        self.DNI = DNI
        self.legajo = legajo
        self.fecha_de_nacimiento = fecha_de_nacimiento
    def mostrar(self):
        print(f" El/La estudiante {self.apellido}{self.nombre}, DNI {self.DNI},Nºlegajo {self.legajo} y fecha de nacimiento {self.fecha_de_nacimiento}")

escuela =[]
notas1 = []
notas2 = []
notas3 = []
#funciones de los alumnos

#Crear alumno
def crear_alumno():
    nuevo_dni = int(input('Ingrese el DNI del alumno'))
    nuevo_nombre = input('Ingrese el nombre del alumno')
    nuevo_apellido = input('Ingrese el apellido del alumno')
    nuevo_fecha_nacimiento = int(input('Ingrese la fecha de nacimiento'))
    nuevo_legajo = int(input('Ingrese el numero de legajo'))
    nuevo_alumno = Alumno(nuevo_dni,nuevo_legajo,nuevo_nombre,nuevo_apellido,nuevo_fecha_nacimiento)
    escuela.append(nuevo_alumno)
    print('Se agrego un nuevo alumno')
    return nuevo_alumno

#Funciones para los alumnos
def mostrar_alumnado():
    if not escuela:
        print('No hay alumnos')
        return
    print('Hay alumnos')
    for libro in escuela: #recursividad
        libro.mostrar()

#modificar alumno
def modificar_archivo():
    for alumno in escuela:
        legajo = int(input('Ingrese el numero de legajo!'))
        if alumno.legajo ==legajo and len(legajo) == 8:
            nuevo_nombre = alumno.nombre
            nuevo_apellido = alumno.apellido
            alumno_modificado = Alumno(nuevo_nombre,nuevo_apellido)
            print('Se ha modificado el archivo del alumno')

#eliminar alumno
def eliminar_archivo():
    for alumno in escuela:
        legajo = int(input('Escriba el numero de legajo'))
        if alumno.legajo == legajo and len(legajo) == 8:
            escuela.remove(alumno)
            print('Alumno eliminado')
        else:
            print('No eliminaste al alumno!')
#Calcular el promedio de alumno 1
def calcular_promedio():
    if len(notas1) == 0:
        print('Esta vacio,escriba algo!')
    elif len(notas1) !=0:
        print(f"{sum(notas1)/len(notas1)}")
#Añadir notas
def añadir_mas_notas1():
    try:
        opcion_notas1 = float(input('Escriba las notas que desea agregar!'))
        notas1.append(opcion_notas1)
    except TypeError:
        print('Escriba una nota numerica, animal!')
def modificar_notas():
    try:
        for i in notas1:
            posicion_de_notas1 = int(input('Escriba la posicion de nota que desea modificar'))
            if posicion_de_notas1 == i:
                print('Escriba la nota modificada')
                notas1_modificar = float(input('Escriba las notas que desea agregar!'))
                notas1[i] = notas1_modificar # lo guarda en una variable
                print('Nota agregadas')
    except TypeError:
        print('Escriba una nota')

print('-'*30)
print('MENU')
print('1:AGREGAR ALUMNO')
print('2:ELIMINAR ALUMNO')
print('3:MOSTRAR ALUMNADO')
print('4:VACIAR ESCUELA')
print('5:MODIFICAR ALUMNO')
print('6.AÑADIR NOTAS')
print('7.MODIFICAR NOTAS')
print('-'*30)

opcion = int(input('Escoja una opcion'))

if opcion == "":
    print('Escriba algo!')
if opcion == 1:
    print('Ha escogido la opcion 1:AGREGAR ALUMNO')
    print('Escriba los datos del alumno que desea agregar!')
    print('Agregue el nombre, el apellido,el DNI, numero de legajo y fecha de nacimiento')
    alumno=crear_alumno()
    print('Ha agregado un alumno')
    subopcion1 = input('Desea agregar mas alumnos?(S/N)')
    if subopcion1 == 'S':
        crear_alumno()
    elif subopcion1 == 'N':
        print('Ha vuelto al menu principal')
        print('1:AGREGAR ALUMNO')
        print('2:ELIMINAR ALUMNO')
        print('3:MOSTRAR ALUMNADO')
        print('4:VACIAR ESCUELA')
        print('5:MODIFICAR ALUMNO')
        subopcion2 = int(input('Escoja una opcion'))
        if subopcion2 == 1:
            print('Ha escogido la opcion 1:AGREGAR ALUMNO')
            print('Escriba los datos del alumno que desea agregar!')
            print('Agregue el nombre, el apellido,el DNI, numero de legajo y fecha de nacimiento')
            crear_alumno()
        elif subopcion2 == 2:
            print('Ha escogido la opcion 2:ELIMINAR ALUMNO')
            print('Escoja la ubicacion del archivo del alumno que desea eliminar. Escribalo de forma numerica')
            for i in escuela:
                subopcion3 = int(input('Escriba el numero de la posicion del alumno que desea eliminar'))
                if subopcion3 == i:
                    escuela.remove(i)
                    print('Se ha eliminado el alumno')
                else:
                    print('No se ha eliminado el alumno')
        elif subopcion2 == 3:
            print('Ha escogido la opcion 3:MOSTRAR ALUMNADO')
            for i in escuela:
                if len(escuela) == 0:
                    print('La escuela esta vacia')
                elif len(escuela) !=0:
                    print(i.mostrar())
        elif subopcion2 == 4:
            print('Ha escogido la opcion 4:VACIAR ESCUELA')
            if len(escuela) == 0:
                print('Su escuela esta vacia')
            elif len(escuela) != 0:
                escuela.clear()
                print('Escuela vacia!')
        elif subopcion2 == 5:
            print('Ha escogido la opcion 5:MODIFICAR ALUMNO')
            modificar_archivo()
elif opcion == 2:
    print('Ha escogido la opcion 2:ELIMINAR ALUMNO')
    print('Escoja la ubicacion del archivo del alumno que desea eliminar')
    for i in escuela:
        subopcion1 = int(input('Escriba el numero de la ubicacion del archivo del alumno que desea eliminar'))
        if subopcion1 ==i:
            escuela.remove(i)
            print('Se ha eliminado el alumno')
        else:
            print('No se ha eliminado el alumno')
elif opcion == 3:
    print('Ha escogido la opcion 3:MOSTRAR ALUMNADO')
    for i in escuela:
        if len(escuela) == 0:
            print('La escuela esta vacia')
        elif len(escuela) !=0:
            print(i.mostrar())
elif opcion == 4:
    print('Ha escogido la opcion 4:VACIAR ESCUELA')
    if len(escuela) == 0:
        print('Su escuela esta vacia')
    elif len(escuela) != 0:
        escuela.clear()
        print('Escuela vacia!')
elif opcion == 5:
    print('Ha escogido la opcion 5:MODIFICAR ALUMNO')
    for i in escuela:
        i.modificar_archivo()
#Promedio, año actual, direccion, amonestaciones,turno
