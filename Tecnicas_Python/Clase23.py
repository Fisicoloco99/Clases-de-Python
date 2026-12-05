# =================================================================
# ACTIVIDAD 6: HACER UN EXPLORADOR DE ARCHIVOS
# =================================================================
# Este programa permite navegar por las carpetas del sistema
# similar al Explorador de Windows pero desde la consola
import os
# =================================================================
# ENCABEZADO DEL PROGRAMA
# =================================================================
# Muestro un título con separadores para que se vea lindo
print(f"=====================NAVEGADOR DE ARCHIVOS=========================================")
# =================================================================
# BUCLE PRINCIPAL (se ejecuta hasta que el usuario elija salir)
# =================================================================
while True:
    # ------------------------------------------------------------
    # MENÚ DE OPCIONES
    # ------------------------------------------------------------
    # Muestro las opciones disponibles para el usuario
    print(f"1.El usuario ve donde esta")
    print(f"2.El usuario se le muestra las carpetas y se muestra en forma de lista")
    print(f"3.El usuario selecciono cambiar ruta")
    print(f"4.El usuario se le muestra los archivos y verifica que sean archivos en forma de lista")
    print(f"5.El usuario puede salir")
    
    # Pido al usuario que elija una opción y la convierto a entero
    op = int(input(f"Elija una opcion numerica, NO palabras"))
    
    # ------------------------------------------------------------
    # OPCIÓN 1: MOSTRAR DIRECTORIO ACTUAL
    # ------------------------------------------------------------
    if op == 1:
        print(f"Seleccionaste la opcion 1")
        # os.getcwd() = Get Current Working Directory
        # Devuelve la ruta completa donde estás parado
        variable1 = os.getcwd()
        print(f"Usted esta aqui {variable1}")
    

        # ------------------------------------------------------------
        # OPCIÓN 2: MOSTRAR CARPETAS (SOLO CARPETAS)
        # ------------------------------------------------------------
    elif op == 2:
        print(f"Seleccionaste la opcion 2")
        #os.listdir() devuelve una lista con TODO lo que hay en la carpeta actual
        for i in os.listdir():
            # os.path.isdir() verifica si es una CARPETA (directory)
            # isdir = is directory (¿es carpeta?)
            if os.path.isdir(i):
                print(i)  # Muestro solo carpetas, no archivos
     # ------------------------------------------------------------
 # OPCIÓN 3: CAMBIAR DE CARPETA (NAVEGAR)
 # ------------------------------------------------------------
    elif op == 3:
            print(f"Seleccionaste la opcion 3")
            # Pido el nombre de la carpeta a la que quiero entrar
            nombre_de_carpeta = input('Escriba nombre de carpeta: ')
            if os.path.exists(nombre_de_carpeta):
                print("Existe")
                print(f"Ahora puede moverse a otra carpeta")
                # os.chdir() = Change Directory (cambiar de carpeta)
                # Esto mueve la ubicación actual a la carpeta que elegiste
                print(os.chdir(nombre_de_carpeta))    #Esto va a mostrar None, está bien
            else:
                print("No existe, intente de nuevo")
                continue

    # ------------------------------------------------------------
    # OPCIÓN 4: MOSTRAR ARCHIVOS (SOLO ARCHIVOS)
    # ------------------------------------------------------------
    elif op == 4:
        print(f"Seleccionaste la opcion 4")
        # Recorro todo lo que hay en la carpeta actual
        for a in os.listdir():
        # os.path.isfile() verifica si es un ARCHIVO (file)
        # isfile = is file (¿es archivo?)
            if os.path.isfile(a):
                    print(a)  # Muestro solo archivos, no carpetas
    # ------------------------------------------------------------
    # OPCIÓN 5: SALIR DEL PROGRAMA
    # ------------------------------------------------------------
    elif op == 5:
        print(f"Seleccionaste la opcion 5")
        print(f"Adios!")
        break  # break sale del bucle while True
    # ------------------------------------------------------------
    # OPCIÓN INVÁLIDA (no es 1,2,3,4,5)
    # ------------------------------------------------------------
    else:
        print(f"Opcion invalida. Vuelva a ingresar otra")
        continue  # continue vuelve al principio del bucle


# =================================================================
# FUNCION 1: MOSTRAR DIRECTORIO ACTUAL
# =================================================================
# Consigna: Hacer una funcion que muestre el directorio actual
#           donde estemos, lo imprima y lo retorne
def mostrar():
    # os.getcwd() = Get Current Working Directory
    # Devuelve la ruta completa donde estas parado
    directorio = os.getcwd()
    print(f"Directorio actual: {directorio}")
    return directorio


# =================================================================
# FUNCION 2: CREAR CARPETAS
# =================================================================
# Consigna: Crear una funcion que cree carpetas dandole como parametro su nombre
def crear_carpetas(variable1):
    # os.makedirs() = Make Directories
    # Crea una carpeta (o varias si pones rutas como "carpeta1/carpeta2")
    try:
        os.makedirs(variable1, exist_ok=False)
        print(f"Carpeta '{variable1}' creada exitosamente")
        return True
    except FileExistsError:
        print(f"ERROR: La carpeta '{variable1}' ya existe")
        return False
    except Exception as e:
        print(f"ERROR: No se pudo crear la carpeta - {e}")
        return False


# =================================================================
# FUNCION 3: ELIMINAR ARCHIVOS
# =================================================================
# Consigna: Eliminar archivos a gusto
def eliminar(variable2):
    # os.remove() elimina un archivo (CUIDADO! no va a la papelera)
    # Primero verifico si el archivo existe antes de borrar
    if os.path.exists(variable2):
        if os.path.isfile(variable2):
            try:
                os.remove(variable2)
                print(f"Archivo '{variable2}' eliminado correctamente")
                return True
            except Exception as e:
                print(f"ERROR: No se pudo eliminar - {e}")
                return False
        else:
            print(f"ERROR: '{variable2}' no es un archivo, es una carpeta")
            return False
    else:
        print(f"ERROR: El archivo '{variable2}' no existe")
        return False


# =================================================================
# FUNCION 4: BUSCAR ARCHIVOS POR EXTENSION
# =================================================================
# Consigna: Buscar archivos por su extension
def buscador_de_archivos(extension):
    # Lista para guardar los archivos encontrados
    encontrados = []
    
    # Recorro todos los elementos de la carpeta actual
    for i in os.listdir():
        # os.path.isfile() verifica si es un ARCHIVO (no carpeta)
        if os.path.isfile(i):
            # i.endswith() verifica si el nombre TERMINA con esa extension
            # Corregido: endswith (con 's') no endwith
            if i.endswith(extension):
                encontrados.append(i)
                print(f"Archivo encontrado: {i}")
    
    # Muestro el resultado de la busqueda
    if encontrados:
        print(f"\nSe encontraron {len(encontrados)} archivo(s) con extension '{extension}':")
        for archivo in encontrados:
            print(f"  - {archivo}")
    else:
        print(f"No se encontraron archivos con extension '{extension}'")
    
    return encontrados


# =================================================================
# FUNCION 5: VERIFICAR SI ES ARCHIVO O CARPETA
# =================================================================
# Consigna: Verificar si un elemento es archivo o carpeta
def verificar_tipo(elemento):
    if os.path.exists(elemento):
        if os.path.isfile(elemento):
            print(f"'{elemento}' es un ARCHIVO")
            return "archivo"
        elif os.path.isdir(elemento):
            print(f"'{elemento}' es una CARPETA")
            return "carpeta"
    else:
        print(f"ERROR: '{elemento}' no existe")
        return None


# =================================================================
# FUNCION 6: LISTAR CONTENIDO DE CARPETA
# =================================================================
# Consigna: Mostrar todo el contenido de la carpeta actual
def listar_contenido():
    print(f"\nContenido de: {os.getcwd()}")
    print("-" * 40)
    
    # Primero muestro las carpetas
    print("CARPETAS:")
    for elemento in os.listdir():
        if os.path.isdir(elemento):
            print(f"  [DIR]  {elemento}")
    
    # Luego muestro los archivos
    print("\nARCHIVOS:")
    for elemento in os.listdir():
        if os.path.isfile(elemento):
            # Muestro el tamaño del archivo
            tamaño = os.path.getsize(elemento)
            print(f"  [FILE] {elemento} ({tamaño} bytes)")


# =================================================================
# FUNCION 7: OBTENER INFORMACION DEL ARCHIVO
# =================================================================
def info_archivo(nombre_archivo):
    if os.path.exists(nombre_archivo) and os.path.isfile(nombre_archivo):
        tamaño = os.path.getsize(nombre_archivo)
        print(f"\nInformacion de '{nombre_archivo}':")
        print(f"  Tamaño: {tamaño} bytes")
        print(f"  Ruta completa: {os.path.abspath(nombre_archivo)}")
        return True
    else:
        print(f"ERROR: '{nombre_archivo}' no es un archivo valido")
        return False


# =================================================================
# FUNCION 8: RENOMBRAR ARCHIVO O CARPETA
# =================================================================
def renombrar(original, nuevo):
    if os.path.exists(original):
        try:
            os.rename(original, nuevo)
            print(f"'{original}' renombrado a '{nuevo}' correctamente")
            return True
        except Exception as e:
            print(f"ERROR: No se pudo renombrar - {e}")
            return False
    else:
        print(f"ERROR: '{original}' no existe")
        return False


# =================================================================
# PROGRAMA PRINCIPAL (MENU INTERACTIVO)
# =================================================================

# Variable para controlar el bucle
opcion = 0

while opcion != 9:
    print("\n" + "=" * 50)
    print("           EXPLORADOR DE ARCHIVOS - MENU")
    print("=" * 50)
    print("1. Mostrar directorio actual")
    print("2. Crear carpeta")
    print("3. Eliminar archivo")
    print("4. Buscar archivos por extension")
    print("5. Verificar si es archivo o carpeta")
    print("6. Listar contenido de la carpeta")
    print("7. Ver informacion de un archivo")
    print("8. Renombrar archivo o carpeta")
    print("9. Salir")
    print("-" * 50)
    
    try:
        opcion = int(input("Seleccione una opcion: "))
    except ValueError:
        print("ERROR: Ingrese un numero valido")
        continue
    
    # OPCION 1: Mostrar directorio actual
    if opcion == 1:
        print("\n--- OPCION 1: Mostrar directorio actual ---")
        mostrar()
    
    # OPCION 2: Crear carpeta
    elif opcion == 2:
        print("\n--- OPCION 2: Crear carpeta ---")
        nombre_carpeta = input("Ingrese el nombre de la carpeta a crear: ")
        crear_carpetas(nombre_carpeta)
    
    # OPCION 3: Eliminar archivo
    elif opcion == 3:
        print("\n--- OPCION 3: Eliminar archivo ---")
        nombre_archivo = input("Ingrese el nombre del archivo a eliminar: ")
        eliminar(nombre_archivo)
    
    # OPCION 4: Buscar archivos por extension
    elif opcion == 4:
        print("\n--- OPCION 4: Buscar archivos por extension ---")
        extension_buscar = input("Ingrese la extension a buscar (ej: .txt, .py, .jpg): ")
        # Si el usuario no pone el punto, se lo agrego
        if not extension_buscar.startswith("."):
            extension_buscar = "." + extension_buscar
        buscador_de_archivos(extension_buscar)
    
    # OPCION 5: Verificar tipo (archivo o carpeta)
    elif opcion == 5:
        print("\n--- OPCION 5: Verificar tipo ---")
        nombre_elemento = input("Ingrese el nombre del archivo o carpeta: ")
        verificar_tipo(nombre_elemento)
    
    # OPCION 6: Listar contenido
    elif opcion == 6:
        print("\n--- OPCION 6: Listar contenido ---")
        listar_contenido()
    
    # OPCION 7: Informacion de archivo
    elif opcion == 7:
        print("\n--- OPCION 7: Informacion de archivo ---")
        nombre_archivo_info = input("Ingrese el nombre del archivo: ")
        info_archivo(nombre_archivo_info)
    
    # OPCION 8: Renombrar
    elif opcion == 8:
        print("\n--- OPCION 8: Renombrar ---")
        nombre_original = input("Ingrese el nombre actual: ")
        nombre_nuevo = input("Ingrese el nuevo nombre: ")
        renombrar(nombre_original, nombre_nuevo)
    
    # OPCION 9: Salir
    elif opcion == 9:
        print("\nGracias por usar el explorador de archivos. Hasta luego!")
    
    # Opcion invalida
    else:
        print("ERROR: Opcion invalida. Seleccione un numero del 1 al 9")


# =================================================================
# EJERCICIO ADICIONAL: CREAR MULTIPLES CARPETAS CON FOR
# =================================================================
print("\n" + "=" * 50)
print("           CREANDO MULTIPLES CARPETAS")
print("=" * 50)

nombre_base = input("Ingrese el nombre base para las carpetas: ")

try:
    cantidad = int(input("Cuantas carpetas quiere crear: "))
except ValueError:
    print("ERROR: Ingrese un numero valido")
    cantidad = 0

# Bucle for para crear varias carpetas
for i in range(cantidad):
    nombre_carpeta = f"{nombre_base}_{i+1}"
    try:
        os.makedirs(nombre_carpeta, exist_ok=False)
        print(f"Carpeta '{nombre_carpeta}' creada")
    except FileExistsError:
        print(f"La carpeta '{nombre_carpeta}' ya existe")
    except Exception as e:
        print(f"Error creando '{nombre_carpeta}': {e}")

print(f"\nProceso completado. Se intentaron crear {cantidad} carpetas.")

# =================================================================
# RESUMEN DE FUNCIONES DEL MODULO OS USADAS
# =================================================================
print("\n" + "=" * 50)
print("           RESUMEN DE FUNCIONES OS")
print("=" * 50)
print("os.getcwd()      -> Obtener directorio actual")
print("os.listdir()     -> Listar contenido de directorio")
print("os.makedirs()    -> Crear carpetas (incluye subcarpetas)")
print("os.remove()      -> Eliminar archivo")
print("os.path.exists() -> Verificar si existe archivo o carpeta")
print("os.path.isfile() -> Verificar si es archivo")
print("os.path.isdir()  -> Verificar si es carpeta")
print("os.path.getsize()-> Obtener tamaño del archivo en bytes")
print("os.path.abspath()-> Obtener ruta absoluta")
print("os.rename()      -> Renombrar archivo o carpeta")
print("os.path.join()   -> Unir rutas de forma compatible")
print("os.getenv()      -> Obtener variable de entorno")
print("os.name          -> Nombre del sistema operativo")
print("os.sep           -> Separador de rutas ('/' o '\\')")
print("=" * 50)