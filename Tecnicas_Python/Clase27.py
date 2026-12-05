# Importamos el módulo 'os' para poder interactuar con el sistema operativo
# (renombrar archivos, eliminarlos, etc.)
import os

# Definimos la función para crear una nota (archivo de texto)
def crear_notas(nombre):                           # La función recibe un parámetro: 'nombre'
    nombre_nuevo = nombre + ".txt"                 # Le agregamos la extensión .txt al nombre
    mensaje = str(input('Escriba su mensaje! '))   # Pedimos al usuario que escriba el contenido de la nota
    with open(nombre_nuevo, 'w') as archivo:       # Abrimos (o creamos) el archivo en modo escritura ('w')
        archivo.write(mensaje)                     # Escribimos el mensaje dentro del archivo y se guarda automáticamente al salir del 'with'

        # Definimos la función para renombrar un archivo
def renombrar(viejo_nombre, nuevo_nombre):         # Recibe dos parámetros: el nombre actual y el nuevo nombre
    os.rename(viejo_nombre, nuevo_nombre)          # Usamos os.rename() para cambiar el nombre del archivo
    print('Renombrado exitosamente')               # Avisamos al usuario que la operación fue exitosa

    # Definimos la función para eliminar un archivo
def eliminar_archivo(nombre):                      # Recibe un parámetro: el nombre del archivo a eliminar
    print('Vamos a eliminar el archivo!')           # Mensaje informativo antes de borrar
    os.remove(nombre)                              # os.remove() elimina el archivo del sistema
    print('archivo borrado!')                # Confirmación de que se eliminó

################################################################################################################
while True:
    print("=" * 20)                                # Imprime una línea de 20 signos igual para decorar
    print("Gestor de notas")                       # Título del programa
    print("=" * 20)                                # Otra línea decorativa
    print('1. Crear notas')                         # Opción 1 del menú
    print('2. Renombrar notas')                     # Opción 2 del menú
    print('3. Eliminar notas')                      # Opción 3 del menú
    print('4. Salir')                               # Opción 4 del menú
    op = int(input('Eliga una de las operaciones, solo numeros!: '))  # Pedimos al usuario que elija una opción numérica

    # Estructura condicional para ejecutar la opción elegida
    if op == 1:
        print('Eligio la operacion 1')             # Confirmación de la opción elegida
        var1 = input('Introduzca el nombre del archivo: ')  # Pedimos el nombre para la nueva nota
        crear_notas(var1)                           # Llamamos a la función crear_notas con el nombre ingresado
    elif op == 2:
        print('Eligio la operacion 2')
        var3 = input('Introduzca el nombre del viejo archivo: ')  # Nombre actual del archivo
        var4 = input('Introduzca el nombre del nuevo archivo: ')  # Nuevo nombre deseado
        renombrar(var3, var4)                       # Llamamos a la función renombrar
    elif op == 3:
        print('Eligio la operacion 3')
        var5 = input('Introduzca el nombre del archivo: ')  # Nombre del archivo a eliminar
        eliminar_archivo(var5)                      # Llamamos a la función eliminar_archivo
    elif op == 4:
        print('Eligio la operacion 4')
        print('Adios!')                             # Mensaje de despedida
        break                                       # Rompemos el bucle while y termina el programa
    # Si el usuario ingresa un número distinto de 1-4, el bucle simplemente vuelve a mostrar el menú