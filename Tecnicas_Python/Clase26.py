import os
#Gestor de archivos compacto con os y usando funciones de la biblioteca
def crear_archivo(nombre,extension):        # Variables nombre , extension
    nombre_nuevo = f"{nombre}.{extension}"  # aca nombro el nuevo archivo
    mensaje = input('Escriba el mensaje que desea')
    with open(nombre_nuevo,'w') as archivo: #aca deberia escribir el archivo y guardarlo
        archivo.write(mensaje)
        if os.path.exists(archivo):
            print('Existe')
        else:
            print('NO existe')
            
variable_de_prueba_1  = input('Nombre de archivo')
extension_de_prueba_1 = input('Nombre de extension')
crear_archivo(variable_de_prueba_1,extension_de_prueba_1)

def renombrar(viejo_nombre,nuevo_nombre):
    if os.path.exists(viejo_nombre):
        print('Tu archivo existe')
        os.rename(viejo_nombre,nuevo_nombre)
        print('Cambio de nombre hecho')
        return True
    else:
        print('NO existe!')
        return False
variable_de_prueba_2 = input('Nombre de viejo archivo')
variable_de_prueba_3 = input('Nombre de nuevo archivo')
renombrar(variable_de_prueba_2,variable_de_prueba_3)

def eliminar_archivos(nombre):
    if os.path.exists(nombre):
        print('Existe')
        os.remove(nombre)
        print('Eliminado exitosamente')
        return True
    else:
        print('NO existe')
        return False


variable_de_prueba_4 = input('Introducir nombre de archivo para eliminar')
eliminar_archivos(variable_de_prueba_4)