#27-6-2026 Depuracion de codigo
import os                       #importa el modulo os

BASE = "usuarios"# es unba constaste, no cambia

def iniciar_sistema():          #esta bien
    if not os.path.exist(BASE): # ERROR: debe ser os.path.exists (falta la s)
        os.makedir(BASE)        # ERROR: debe ser os.makedirs (falta la s)
        print("Carpeta creada") #imprima como mensaje de confirmacion carpeta  creada
    else:                       #sino se cumple
        print("Sistema listo")  #imprime  mensaje de sistema listo

def guardar_usuario(nombre, edad):             #le pasamos parametros edad y nombre
    ruta = os.path.join(BASE, nombre + ".txt") #guarda ruta, une carpeta y archivo
    # falta with open (pero se puede hacer con open/close)
    archivo = open(ruta, "w")                  # creamos archivo
    archivo.write("Nombre:" + nombre + "\n")   #escribe nombre de archivo
    archivo.write("Edad:" + edad + "\n")       #escribe edad?
    archivo.close                              # ERROR: faltan parentesis -> archivo.close()

def leer_usuario(nombre):
    ruta = os.join(BASE, nombre + ".txt")     # ERROR: debe ser os.path.join
    if os.path.exists(ruta):                 #cheque que la ruta exista
        # falta with open
        archivo = open(ruta, "r")            #esto esta bien porque lee el archivo
        contenido = archivo.read             # ERROR: faltan parentesis -> archivo.read()
        archivo.close()                      #cierra el archivo, puse parentesis
        return contenido                    #devolveria el archivo contenido
    else                                    # ERROR: falta dos puntos : despues de else
    return None                         #devuelve none

def listar_usuarios():                      #no tiene parametro
    archivos = os.listdir(BASE)             #muestra la lista de archivos de BASE
    usuarios = []                          #lista vacia
    for archivo in archivos:               #recorre los elementos in archivos
        if archivo.endswith(".txt")        # ERROR: falta dos puntos :
            usuarios.append(archivo)       #agrega archivo en la lista usuarios
            return usuario                         # ERROR: variable incorrecta -> debe ser usuarios

def eliminar_usuario(nombre):              #tiene como parametro nombre
    ruta = os.path.join(BASE, nombre + ".txt")
    if os.path.exist(ruta):                    # ERROR: debe ser os.path.exists
        os.removee(ruta)                       # ERROR: debe ser os.remove
        print("Usuario eliminado")
    else:                                      #sino
        print("No existe")

def calcular_promedio():                       #no tiene parametros
    archivos = listar_usuarios()               #usa la funcion como parte de la otra, casi como recursion solo que aca no es, aca es para terminar otra funcion
    total = 0                                  #variable bandera
    for archivo in archivos:                   #recorre cada archivo de archivos
        ruta = os.path.join(BASE, archivo)     #une la ruta de BASE y archivo
        f = open(ruta, "r")                    #abre archivo
        lineas = f.readlines()                 #lee todas las lineas
        edad = int(lineas[1].split(":")[1])    #obtiene la edad (segunda linea)
        total += edad
        f.close()                              #falta cerrar el archivo
        # ERROR: promedio mal calculado y mal indentado
        #promedio = total / len(archivo)           #archivo no es la lista
        promedio = total / len(archivos)           #correccion, pero debe ir fuera del for
        return promedio
#=========================================================================================================================================================================
#27-6-2026 Depuracion de codigo - corregido
import os

BASE = "usuarios"   # constante, no cambia

def iniciar_sistema():
    if not os.path.exists(BASE):   # corregido: exists con s
        os.makedirs(BASE)          # corregido: makedirs con s
        print("Carpeta creada")
    else:
        print("Sistema listo")

def guardar_usuario(nombre, edad):
    ruta = os.path.join(BASE, nombre + ".txt")
    archivo = open(ruta, "w")
    archivo.write("Nombre:" + nombre + "\n")
    archivo.write("Edad:" + str(edad) + "\n")   # conversion a str por si edad es int
    archivo.close()    # parentesis agregados

def leer_usuario(nombre):
    ruta = os.path.join(BASE, nombre + ".txt")   # corregido: os.path.join
    if os.path.exists(ruta):
        archivo = open(ruta, "r")
        contenido = archivo.read()   # parentesis agregados
        archivo.close()
        return contenido
    else:                            # dos puntos agregados
        return None

def listar_usuarios():
    archivos = os.listdir(BASE)
    usuarios = []
    for archivo in archivos:
        if archivo.endswith(".txt"):   # dos puntos agregados
            usuarios.append(archivo)
            return usuarios                    # corregido: usuarios (no usuario)

def eliminar_usuario(nombre):
    ruta = os.path.join(BASE, nombre + ".txt")
    if os.path.exists(ruta):           # corregido: exists
        os.remove(ruta)                # corregido: remove (sin e)
        print("Usuario eliminado")
    else:
        print("No existe")

def calcular_promedio():
    archivos = listar_usuarios()       # lista de nombres de archivos
    if not archivos:                   # si no hay usuarios, evitar division por cero
        return 0
    total = 0
    for archivo in archivos:
        ruta = os.path.join(BASE, archivo)
        f = open(ruta, "r")
        lineas = f.readlines()
        f.close()
        # se asume que la segunda linea tiene formato "Edad:XX"
        edad = int(lineas[1].split(":")[1])
        total += edad
        promedio = total / len(archivos)
        return promedio
#===================================================================================================================================================================
import bibloteca                               # ERROR: el nombre del modulo es biblioteca (con 'i'), no bibloteca
from biblioteca import calcular_promedios      # ERROR: mezcla importacion de modulo y funcion, ademas 'calcular_promedios' podria ser 'calcular_promedio'
# Se elige una forma, no ambas. Ademas, ya se importo 'bibloteca' (mal) y luego se usa 'biblioteca'

#bibloteca.iniciar()                            # comentado, no hace falta
biblioteca.iniciar_sistema()                    # ERROR: 'biblioteca' no esta importado directamente, solo 'bibloteca' mal escrito

nombre = input("Ingrese nombre: ")             # bien
edad = input("Ingrese edad: ")                 # bien

bibloteca.guardar_usuario(nombre)              # ERROR: falta pasar el parametro 'edad', ademas el modulo se llama 'biblioteca' correctamente

usuarios = bibloteca.listar_usuario()          # ERROR: la funcion deberia llamarse 'listar_usuarios' (con s al final)

print("Usuarios registrados")

for u in usuarios                              # ERROR: falta dos puntos ':' al final del for
print(u)

datos = biblioteca.leer_usuario(nombre)        # ERROR: 'biblioteca' no esta importado; deberia ser 'bibloteca'

print("Contenido del archivo")
print(datos)

promedio = calcular_promedios()               # ERROR: la funcion se importo como 'calcular_promedios', pero tal vez deberia ser 'calcular_promedio'
# Ademas, se usa sin el modulo

print("Promedio edades:", promedio)

opcion = input("Eliminar usuario? ")

if opcion = "si":                             # ERROR: comparacion es '==', no '='
    bibloteca.eliminar_usuario(nombre)        # ERROR: modulo mal escrito

    print("Programa finalizado"                   # ERROR: falta parentesis de cierre ')'
#====================================================================================================================================================
import biblioteca   # nombre correcto del modulo

biblioteca.iniciar_sistema()   # llamo a la funcion del modulo

nombre = input("Ingrese nombre: ")
edad = input("Ingrese edad: ")

biblioteca.guardar_usuario(nombre, edad)   # paso los dos parametros

usuarios = biblioteca.listar_usuarios()    # nombre correcto de la funcion (con s)

print("Usuarios registrados")
for u in usuarios:                         # dos puntos agregados
    print(u)

    datos = biblioteca.leer_usuario(nombre)    # uso el mismo modulo

    print("Contenido del archivo")
    print(datos)

    promedio = biblioteca.calcular_promedio()  # llamo a la funcion desde el modulo (sin s)

    print("Promedio edades:", promedio)

    opcion = input("Eliminar usuario? ")

    if opcion == "si":                         # comparacion correcta
        biblioteca.eliminar_usuario(nombre)

        print("Programa finalizado")               # parentesis cerrado