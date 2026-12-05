import os#Importo el sistema operativo, manipula archivos, directorios, capertas y demas
# Digamos que tengo un archivo y me permite saber el directorio
#os.getcwd()         #Nos permite ver la ruta del archivo que querramos
#print(os.getcwd())  #/home/programador4/Documentos/programador4
#print(os.listdir()) #Muestra en que archivo estamos, mnuestra archivos internos
#os.path.exist()     #Esto es para renombrar un archivo existente
#os.path.join()      #Permite crear rutas compatibles,entrar a rutas y mucho mas
#os.path.getsize()   #Me da el tamaño del archivo que yo quiero
#os.path.isfile()    #Diferencia de un archivo,son para preguntar
#os.path.isdir()     #Diferencia de una carpeta, son para preguntar
#os.makedirs()       #Crear varias carpetas, puede ser usado para virus
#os.chdir            #Cambiamos de ruta de carpeta
#os.rmdir()          #Remueve carpeta vacias
#os.walk()           # Recorre la carpeta

#Ejercicio 1: mostrar carpetas y archivos
#list = os.listdir() #Es una variable lista
#print(list)         #Muetra la carpetas en forma de lista

#Ejercicio 2: Creo una carpeta vacia
#var1 = input(f"Nombre de carpeta")  #Creo el nombre de la carpeta mediante un input
#var2 = os.makedirs(var1)            #Con esto me hace la carpeta vacia
#var3 = os.path.exists(var1)         #Aca lo que uno hace es chequear que si existe el archivo o carpeta vacia
#os.getcwd()

#Ejercicio 3: Ver si existe la carpeta
#if var3:                            #Se prueba con un if
    #    print("Se creo la carpeta")
    #else:
        #    print("No se creo la carpeta, proba de nuevo")
        #EJERCICIO 4: ESCRIBIR ARCHIVO R O W
        #Usamos  os.chdir("Carpeta")
        #os.chdir("Desktop") #Entro al Desktop
        #os.getcwd()         #Para ver la direccion
        #Aparece la direccion y el archivo que estoy ahora
        #palabra reservada WITH
        #with open("COSA1.txt","w") as f:          #SE ESCRIBE CON W:WRITE O R:READ
            #    f.write("Hola que tal? como estas?")  #Escribir dentro del archivo
            #EJERCICIO 5: RENOMBRAR ARCHIVO
            #os.rename("COSA1.txt","COSA2.txt")       #Aca renombro
            #EJERCICIO 6: BORRAR ARCHIVO
            #os.remove("COSA2.txt")                   #Aca elimo el archivo
            #EJERCICIO 7: BORRAR CARPETA VACIA
            #os.rmdir("Nahuel")                       #Aca elimo la CARPETA, CHEQUEAR PRIMERO DONDE ESTA LA CARPETA
            #EJERCICIO 8: Vamos a hacer un programa para cuentos archivos que hay en una carpeta , uso with , for ,cree 5 carpetas diferentes con un for

vont=0
variable_carpetas = input(f"Nombre de carpeta") #para poner nombres
for i in range(5000):
    os.makedirs(variable_carpetas+str(vont))
    vont=vont+1 #creo carpetas
    print('Existe la carpeta!')
    #====================================================================
    # EJERCICIO 5: PROGRAMA PARA CONTAR ARCHIVOS EN UNA CARPETA
    # =================================================================
    # Consigna: Crear un programa que cuente archivos en una carpeta
    # Tambien crea 5000 carpetas con un bucle for (CUIDADO! son muchas)
    # Usa: with (para archivos), for (para bucles), os.makedirs (para carpetas)
    # =================================================================

import os  # Importo el modulo os para trabajar con el sistema de archivos

# =================================================================
# PRIMERA PARTE: CREAR 5000 CARPETAS (MUCHO CUIDADO CON ESTO)
# =================================================================
# ¡ADVERTENCIA! Este codigo va a crear 5000 carpetas en tu computadora
# Si no quieres llenar tu disco, cambia 5000 por un numero mas chico (ej: 5)

vont = 0  # Variable contador que empieza en 0, se usara para numerar las carpetas

# Pido al usuario el nombre base para las carpetas
# Ejemplo: si el usuario escribe "carpeta", se crearan:
    # carpeta0, carpeta1, carpeta2, carpeta3, ... hasta carpeta4999
variable_carpetas = input(f"Nombre de carpeta: ")  # Guardo el nombre base

# Bucle for que se repite 5000 veces (i toma valores de 0 a 4999)
for i in range(5000):
    # os.makedirs() crea una carpeta
    # Le paso el nombre base + el numero de contador
    # Ejemplo: si variable_carpetas = "prueba" y vont = 0 → "prueba0"
    os.makedirs(variable_carpetas + str(vont))

    vont = vont + 1  # Incremento el contador para la proxima carpeta
    # vont += 1 es lo mismo

    print('Existe la carpeta!')  # Mensaje que se imprime cada vez que crea una carpeta
    # ¡OJO! Este mensaje es incorrecto porque la carpeta se acaba de crear
    # Deberia decir "Carpeta creada" en lugar de "Existe la carpeta"


    # =================================================================
    # EXPLICACION DETALLADA DE CADA LINEA
    # =================================================================

    """
    Linea 1: vont = 0
    - Creo una variable llamada 'vont' que empieza en 0
    - Esta variable se va a usar como contador para numerar las carpetas
    - Ejemplo: carpeta0, carpeta1, carpeta2, etc.

    Linea 2: variable_carpetas = input(f"Nombre de carpeta")
    - Pido al usuario que ingrese el nombre base
    - El f-string permite poner variables dentro del texto
    - Lo que escribe el usuario se guarda en 'variable_carpetas'

    Linea 3: for i in range(5000):
        - Bucle que se ejecuta 5000 veces
        - 'i' toma valores: 0, 1, 2, 3, ..., 4999
        - ¡5000 carpetas son MUCHAS! Puede llenar tu disco duro

        Linea 4: os.makedirs(variable_carpetas + str(vont))
        - Concatena el nombre base + el numero del contador convertido a string
        - Ejemplo: "prueba" + "0" = "prueba0"
        - Crea la carpeta con ese nombre en el directorio actual

        Linea 5: vont = vont + 1
        - Suma 1 al contador
        - Ahora vont vale 1
        - En la siguiente vuelta del bucle se creara "prueba1"

        Linea 6: print('Existe la carpeta!')
        - Imprime un mensaje cada vez que crea una carpeta
        - ¡ERROR DE LOGICA! El mensaje deberia ser "Carpeta creada"
        - "Existe" significa que ya estaba ahi, pero la acabamos de crear
        """

        # =================================================================
        # PROGRAMA CORREGIDO Y MEJORADO
        # =================================================================

print("\n" + "=" * 60)
print("PROGRAMA CORREGIDO - CREACION CONTROLADA DE CARPETAS")
print("=" * 60)

import os  # Importo el modulo os

# =================================================================
# VERSION 1: Crear N carpetas (numero elegido por el usuario)
# =================================================================

print("\n--- VERSION 1: Crear carpetas con contador ---")

nombre_base = input("Ingrese el nombre base para las carpetas: ")

# Pregunto cuantas carpetas quiere crear (en lugar de forzar 5000)
try:
    cantidad = int(input("¿Cuantas carpetas desea crear? (recomendado: 5): "))
except ValueError:
    print("ERROR: Ingrese un numero valido")
    cantidad = 5  # Valor por defecto

    # Contador manual
    contador = 0
    for i in range(cantidad):
        nombre_carpeta = nombre_base + str(contador)
        # Verifico si la carpeta ya existe antes de crearla
        if not os.path.exists(nombre_carpeta):
            os.makedirs(nombre_carpeta)
            print(f"Carpeta '{nombre_carpeta}' CREADA")
        else:
            print(f"La carpeta '{nombre_carpeta}' YA EXISTIA")
            contador = contador + 1

            print(f"\nSe crearon/verificaron {cantidad} carpetas con nombre base '{nombre_base}'")


            # =================================================================
            # VERSION 2: Usar with open para contar archivos en una carpeta
            # =================================================================

            print("\n" + "=" * 60)
            print("VERSION 2: CONTAR ARCHIVOS EN UNA CARPETA")
            print("=" * 60)

            # Primero creo algunos archivos de ejemplo para contar
            print("\nCreando archivos de ejemplo...")

            # Creo 5 archivos .txt dentro de una carpeta
            carpeta_ejemplo = "carpeta_de_prueba"

            # Creo la carpeta si no existe
            if not os.path.exists(carpeta_ejemplo):
                os.makedirs(carpeta_ejemplo)

                # Uso with open para crear archivos dentro de la carpeta
                for i in range(1, 6):  # Creo 5 archivos
                    nombre_archivo = os.path.join(carpeta_ejemplo, f"archivo_{i}.txt")
                    with open(nombre_archivo, "w") as archivo:
                        archivo.write(f"Contenido del archivo numero {i}")
                        print(f"  Creado: {nombre_archivo}")

print("\n--- CONTANDO ARCHIVOS ---")

# Funcion para contar archivos en una carpeta
def contar_archivos_en_carpeta(ruta_carpeta):
    """
    Cuenta cuantos archivos hay dentro de una carpeta (sin contar subcarpetas)
    Recibe: ruta_carpeta (string) - la carpeta a analizar
    Retorna: cantidad de archivos (int)
    """
    contador_archivos = 0
    try:
        # Recorro todos los elementos dentro de la carpeta
        for elemento in os.listdir(ruta_carpeta):
            ruta_completa = os.path.join(ruta_carpeta, elemento)
            # Si es un archivo (no carpeta), lo cuento
            if os.path.isfile(ruta_completa):
                contador_archivos += 1
                return contador_archivos
    except FileNotFoundError:
        print(f"ERROR: La carpeta '{ruta_carpeta}' no existe")
        return 0

    # Cuento los archivos en la carpeta de ejemplo
    cantidad_archivos = contar_archivos_en_carpeta(carpeta_ejemplo)
    print(f"La carpeta '{carpeta_ejemplo}' contiene {cantidad_archivos} archivos")


    # =================================================================
    # VERSION 3: Contar archivos por tipo (extension)
    # =================================================================

    print("\n" + "=" * 60)
    print("VERSION 3: CONTAR ARCHIVOS POR EXTENSION")
    print("=" * 60)

def contar_por_extension(ruta_carpeta, extension):
    """
    Cuenta cuantos archivos tienen una extension especifica
    Recibe: ruta_carpeta (string), extension (string, ej: ".txt")
    Retorna: cantidad de archivos con esa extension (int)
    """
    contador = 0
    try:
        for elemento in os.listdir(ruta_carpeta):
            ruta_completa = os.path.join(ruta_carpeta, elemento)
            if os.path.isfile(ruta_completa) and elemento.endswith(extension):
                contador += 1
                return contador
    except FileNotFoundError:
        print(f"ERROR: La carpeta '{ruta_carpeta}' no existe")
        return 0

    # Contar archivos .txt en la carpeta de ejemplo
    txt_count = contar_por_extension(carpeta_ejemplo, ".txt")
    print(f"Archivos .txt en '{carpeta_ejemplo}': {txt_count}")


    # =================================================================
    # VERSION 4: Mostrar informacion completa de una carpeta
    # =================================================================

    print("\n" + "=" * 60)
    print("VERSION 4: INFORMACION COMPLETA DE CARPETA")
    print("=" * 60)

def info_completa_carpeta(ruta_carpeta):
    """
    Muestra informacion detallada de una carpeta:
        - Cantidad total de archivos
        - Cantidad total de subcarpetas
        - Lista de archivos con su tamaño
        - Lista de subcarpetas
        """
        if not os.path.exists(ruta_carpeta):
            print(f"ERROR: La carpeta '{ruta_carpeta}' no existe")
            return

        total_archivos = 0
        total_carpetas = 0
        archivos_info = []
        carpetas_lista = []

        for elemento in os.listdir(ruta_carpeta):
            ruta_completa = os.path.join(ruta_carpeta, elemento)
            if os.path.isfile(ruta_completa):
                total_archivos += 1
                tamaño = os.path.getsize(ruta_completa)
                archivos_info.append(f"    - {elemento} ({tamaño} bytes)")
            elif os.path.isdir(ruta_completa):
                total_carpetas += 1
                carpetas_lista.append(f"    - {elemento}")

                print(f"\n--- INFORMACION DE '{ruta_carpeta}' ---")
                print(f"  Ubicacion: {os.path.abspath(ruta_carpeta)}")
                print(f"  Total archivos: {total_archivos}")
                print(f"  Total subcarpetas: {total_carpetas}")

                if archivos_info:
                    print("\n  ARCHIVOS:")
                    for info in archivos_info:
                        print(info)

                        if carpetas_lista:
                            print("\n  SUBCARPETAS:")
                            for carpeta in carpetas_lista:
                                print(carpeta)

                                # Muestro informacion de la carpeta de ejemplo
                                info_completa_carpeta(carpeta_ejemplo)


                                # =================================================================
                                # VERSION 5: EJEMPLO CORRECTO DEL PROGRAMA ORIGINAL
                                # =================================================================

                                print("\n" + "=" * 60)
                                print("VERSION 5: PROGRAMA ORIGINAL CORREGIDO")
                                print("=" * 60)

                                # Este es el programa original pero corregido y mejorado
    print("\n--- Creando carpetas con nombre base (version controlada) ---")

    nombre_base = input("Ingrese el nombre base para las carpetas: ")

    try:
        cantidad_a_crear = int(input("¿Cuantas carpetas quiere crear? (max 100 recomendado): "))
        if cantidad_a_crear > 100:
            print("ADVERTENCIA: Crear muchas carpetas puede llenar su disco")
            confirmar = input("¿Esta seguro? (s/n): ")
            if confirmar.lower() != 's':
                cantidad_a_crear = 10
                print("Se crearan solo 10 carpetas")
    except ValueError:
        print("Ingrese un numero valido. Se crearan 5 carpetas")
        cantidad_a_crear = 5

        # Variables para el contador
        contador_carpetas = 0
        carpetas_creadas = 0

        for i in range(cantidad_a_crear):
            # Nombre de la carpeta: nombre_base + numero
            nombre_completo = nombre_base + str(contador_carpetas)

            try:
                # Verifico si ya existe antes de crear
                if os.path.exists(nombre_completo):
                    print(f"  '{nombre_completo}' YA EXISTE (no se creo de nuevo)")
                else:
                    os.makedirs(nombre_completo)
                    carpetas_creadas += 1
                    print(f"  '{nombre_completo}' CREADA correctamente")
            except Exception as error:
                print(f"  ERROR al crear '{nombre_completo}': {error}")

                contador_carpetas += 1

                print(f"\nRESUMEN: Se intentaron crear {cantidad_a_crear} carpetas")
                print(f"  - Creadas exitosamente: {carpetas_creadas}")
                print(f"  - Ya existian: {cantidad_a_crear - carpetas_creadas}")


                # =================================================================
                # LIMPIEZA OPCIONAL: ELIMINAR CARPETAS CREADAS (OPCIONAL)
                # =================================================================

                print("\n" + "=" * 60)
                print("LIMPIEZA (OPCIONAL)")
                print("=" * 60)

                respuesta = input("\n¿Desea eliminar las carpetas creadas en este ejercicio? (s/n): ")
                if respuesta.lower() == 's':
                    # Elimino las carpetas de prueba
import shutil  # modulo para eliminar carpetas con contenido

for i in range(cantidad_a_crear):
    nombre_carpeta = nombre_base + str(i)
    if os.path.exists(nombre_carpeta) and os.path.isdir(nombre_carpeta):
        try:
            os.rmdir(nombre_carpeta)  # Solo elimina si esta vacia
            print(f"  Eliminada: {nombre_carpeta}")
        except OSError:
            # Si no esta vacia, uso shutil.rmtree
            shutil.rmtree(nombre_carpeta)
            print(f"  Eliminada (con contenido): {nombre_carpeta}")

            # Tambien elimino la carpeta de ejemplo
            if os.path.exists(carpeta_ejemplo):
                shutil.rmtree(carpeta_ejemplo)
                print(f"  Eliminada: {carpeta_ejemplo}")

                print("\nLimpieza completada.")
            else:
                print("Las carpetas no se eliminaron.")


                # =================================================================
                # RESUMEN DE ERRORES DEL CODIGO ORIGINAL
                # =================================================================

                print("\n" + "=" * 60)
                print("RESUMEN DE ERRORES DEL CODIGO ORIGINAL")
                print("=" * 60)

                print("""
                ERRORES ENCONTRADOS:

                    1. ERROR GRAVE: Crea 5000 carpetas sin preguntar
                    - Solucion: Preguntar al usuario cuantas carpetas quiere crear
                    - Limitar a un numero razonable (max 100 recomendado)

                    2. ERROR DE LOGICA: El mensaje 'Existe la carpeta!'
                    - Es incorrecto porque la carpeta se acaba de crear
                    - Deberia decir 'Carpeta creada correctamente'

                    3. FALTA DE VERIFICACION: No verifica si la carpeta ya existe
                    - Si la carpeta ya existia, os.makedirs da error
                    - Solucion: Usar os.path.exists() antes de crear

                    4. FALTA DE MANEJO DE ERRORES: No usa try/except
                    - Si hay error (permisos, disco lleno) el programa se rompe
                    - Solucion: Envolver en try/except

                    5. NOMBRE DE VARIABLE CONFUSO: 'vont' no es descriptivo
                    - Solucion: Usar 'contador' o 'numero_carpeta'

                    6. SIN IMPORTACION DE OS: El codigo asume que ya esta importado
                    - Solucion: Agregar 'import os' al principio
                    """)
                    # ===================================================================
                    # 1. INFORMACIÓN DEL SISTEMA Y DIRECTORIOS
                    # ===================================================================

                    # os.getcwd() → Get Current Working Directory
                    # Devuelve la ruta absoluta del directorio actual donde se está ejecutando el script.
                    print("Directorio actual:", os.getcwd())

                    # os.listdir() → Lista el contenido del directorio actual (archivos y carpetas)
                    print("Contenido:", os.listdir())

                    # os.getenv(variable) → Obtiene el valor de una variable de entorno
                    # Ejemplo: variable PATH
                    print("PATH:", os.getenv("PATH"))

                    # os.environ → Diccionario con todas las variables de entorno
                    # Se puede acceder como os.environ["PATH"]
                    print("Variables de entorno:", os.environ.get("HOME", "No definida"))

                    # os.name → Nombre del sistema operativo: 'posix' (Linux/Mac) o 'nt' (Windows)
                    print("SO:", os.name)

                    # os.cpu_count() → Número de núcleos del procesador
                    print("Núcleos:", os.cpu_count())

                    # os.sep → Separador de rutas: '/' en Linux/Mac, '\\' en Windows
                    print("Separador:", os.sep)

                    # os.curdir → Directorio actual (por lo general '.')
                    print("Directorio actual simbólico:", os.curdir)

                    # os.pardir → Directorio padre (por lo general '..')
                    print("Directorio padre simbólico:", os.pardir)

                    # ===================================================================
                    # 2. VERIFICACIÓN DE EXISTENCIA Y TIPO
                    # ===================================================================

                    # os.path.exists(ruta) → True si la ruta existe (archivo o carpeta)
                    print("¿Existe 'archivo.txt'?", os.path.exists("archivo.txt"))

                    # os.path.isfile(ruta) → True si es un archivo (y existe)
                    print("¿Es archivo?", os.path.isfile("archivo.txt"))

                    # os.path.isdir(ruta) → True si es un directorio (carpeta)
                    print("¿Es carpeta?", os.path.isdir("mi_carpeta"))

                    # os.path.getsize(ruta) → Tamaño en bytes del archivo
                    if os.path.exists("archivo.txt"):
                        print("Tamaño:", os.path.getsize("archivo.txt"), "bytes")

                        # os.path.getmtime(ruta) → Fecha de última modificación (timestamp)
                        if os.path.exists("archivo.txt"):
                            print("Última modificación:", os.path.getmtime("archivo.txt"))

                            # ===================================================================
                            # 3. MANIPULACIÓN DE RUTAS (sin importar el SO)
                            # ===================================================================

                            # os.path.join(a, b, ...) → Une partes de ruta usando el separador adecuado
                            ruta_completa = os.path.join("carpeta", "subcarpeta", "archivo.txt")
                            print("Ruta unida:", ruta_completa)

                            # os.path.basename(ruta) → Último componente de la ruta (nombre del archivo o carpeta)
                            print("Nombre base:", os.path.basename("/home/usuario/documento.txt"))

                            # os.path.dirname(ruta) → Directorio padre (todo menos el último componente)
                            print("Directorio padre:", os.path.dirname("/home/usuario/documento.txt"))

                            # os.path.abspath(ruta) → Ruta absoluta (a partir de la raíz)
                            print("Ruta absoluta:", os.path.abspath("archivo.txt"))

                            # os.path.splitext(ruta) → Separa nombre y extensión (devuelve tupla)
                            nombre, ext = os.path.splitext("imagen.jpg")
                            print("Nombre:", nombre, "Extensión:", ext)

                            # ===================================================================
                            # 4. CREAR Y ELIMINAR CARPETAS / ARCHIVOS
                            # ===================================================================

                            # os.mkdir(nombre) → Crea UNA carpeta (el directorio padre debe existir)
                            os.mkdir("carpeta_nueva")          # crea una carpeta
                            # os.makedirs(ruta) → Crea carpetas de forma recursiva (crea padres si no existen)
                            os.makedirs("nivel1/nivel2/nivel3") # crea toda la jerarquía

                            # os.rmdir(ruta) → Elimina UNA carpeta VACÍA
                            os.rmdir("carpeta_nueva")           # solo si está vacía

                            # os.removedirs(ruta) → Elimina carpetas vacías recursivamente (desde la más interna)
                            os.removedirs("nivel1/nivel2/nivel3") # elimina nivel3, luego nivel2, luego nivel1 si vacíos

                            # os.remove(archivo) → Elimina un archivo (¡cuidado! no va a la papelera)
                            if os.path.exists("archivo.txt"):
                                os.remove("archivo.txt")

                                # os.rename(actual, nuevo) → Renombra un archivo o carpeta
                                os.rename("viejo_nombre.txt", "nuevo_nombre.txt")

                                # ===================================================================
                                # 5. NAVEGACIÓN ENTRE DIRECTORIOS
                                # ===================================================================

                                # os.chdir(ruta) → Change Directory: cambia el directorio actual de trabajo
                                os.chdir("carpeta_destino")
                                print("Nuevo directorio:", os.getcwd())

                                # os.walk(ruta) → Generador que recorre todo el árbol de directorios
                                # Devuelve una tupla (raiz, lista_carpetas, lista_archivos) por cada carpeta
                                for raiz, carpetas, archivos in os.walk("."):
                                    print(f"En {raiz} hay {len(archivos)} archivos")

                                    # ===================================================================
                                    # 6. EJECUTAR COMANDOS DEL SISTEMA (¡cuidado! solo en sistemas compatibles)
                                    # ===================================================================

                                    # os.system(comando) → Ejecuta un comando en la terminal del sistema
                                    # Devuelve 0 si fue exitoso (depende del SO)
                                    os.system("echo Hola desde la terminal")  # Linux/Mac
                                    # En Windows: os.system("dir")

                                    # ===================================================================
                                    # 7. PROCESOS (principalmente en Unix/Linux)
                                    # ===================================================================

                                    # os.fork() → Crea un proceso hijo (solo Unix). Devuelve 0 en el hijo, PID en el padre
                                    # if os.fork() == 0:
                                        #     print("Soy el proceso hijo")
                                        # else:
                                            #     print("Soy el padre")

                                            # os.getpid() → Devuelve el ID del proceso actual
                                            print("PID del proceso:", os.getpid())

                                            # os.kill(pid, señal) → Envía una señal a un proceso (Unix). Ej: os.kill(1234, 9) mata el proceso
                                            # os.execv(), os.execvp(), os.spawnl(), os.spawnlp() → Reemplazan el proceso actual o crean nuevos
                                            # (son avanzados, no se suelen usar en scripts sencillos)

                                            # ===================================================================
                                            # 8. OTROS
                                            # ===================================================================

                                            # os.urandom(n) → Genera n bytes aleatorios (útil para criptografía)
                                            bytes_aleatorios = os.urandom(16)
                                            print("Bytes aleatorios:", bytes_aleatorios)

                                            # os.scandir(ruta) → Iterador más eficiente que os.listdir() (devuelve objetos DirEntry)
                                            with os.scandir(".") as entries:
                                                for entry in entries:
                                                    if entry.is_file():
                                                        print("Archivo:", entry.name)

                                                        # ===================================================================
                                                        # 9. PERMISOS (Unix/Linux)
                                                        # ===================================================================

                                                        # os.chmod(ruta, modo) → Cambia los permisos de un archivo (ej: 0o755)
                                                        # os.chmod("script.py", 0o755)  # da permisos de ejecución

                                                        # ===================================================================
                                                        # EJEMPLO INTEGRADOR (Explorador de archivos simple)
                                                        # ===================================================================
def explorador():
    """Mini explorador de archivos usando os"""
    ruta = os.getcwd()
    while True:
        print(f"\n📁 Directorio actual: {ruta}")
        print("Contenido:")
        for elemento in os.listdir(ruta):
            tipo = "📄" if os.path.isfile(os.path.join(ruta, elemento)) else "📁"
            print(f"  {tipo} {elemento}")
            opcion = input("\n[1] Entrar a carpeta  [2] Subir  [3] Salir: ")
            if opcion == "1":
                nombre = input("Nombre de la carpeta: ")
                nueva = os.path.join(ruta, nombre)
                if os.path.isdir(nueva):
                    ruta = nueva
                else:
                    print("No es una carpeta válida.")
            elif opcion == "2":
                ruta = os.path.dirname(ruta)
            elif opcion == "3":
                break
            else:
                print("Opción inválida")

                # ¡Descomentar para probar!
                # explorador()