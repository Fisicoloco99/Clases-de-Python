# 1º Clase de SQL
import sqlite3
# sqlite3 es el modulo integrado en Python para manejar bases de datos SQLite.
# Es la base de datos integrada que viene con Python, ideal para generar los primeros DBs (databases).
# No hace falta instalar nada extra, ya viene con Python.

# Primero hay que generar la conexion.
conexion = sqlite3.connect('/home/programacion8/Database/codemaker_nahuel.db')
# Esto crea la conexion con la base de datos.
# Si el archivo .db no existe, SQLite lo crea automaticamente en esa ruta.
# Por cuestion de convencion, el nombre de la base de datos se escribe en minuscula.
# La ruta es la ubicacion donde se guarda el archivo de la base de datos.

print('Hola')  # Esto es para verificar que el codigo llega hasta aca en la terminal.

# ¿Que es una tabla?
# Es donde estan los datos, como una tabla de Excel.
# Los datos en las tablas funcionan parecido a las tablas de Excel.
# La funcionalidad de la base de datos es aparte y distinta:
# tenemos la estructura de la base de datos (las tablas, columnas) y
# lo que guardamos en la base de datos (los registros, filas).

# Se usa cursor.
cursor = conexion.cursor()
# El cursor es un objeto que nos permite ejecutar comandos SQL.
# La base de datos se maneja como objetos.
# El cursor es lo que mas se utiliza; seria como el cursor del mouse.
# execute es ejecutar; ejecuta un SQL statement (sentencia SQL).
# SQL posee sus propias palabras para funcionar.

cursor.execute("""
CREATE TABLE IF NOT EXISTS alumnos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    edad INTEGER
)
""")
# Aca estamos creando una tabla de alumnos.
#
# CREATE TABLE IF NOT EXISTS alumnos(...):
#   - CREATE TABLE: crea una tabla.
#   - IF NOT EXISTS: si ya existe una tabla con ese nombre, no la crea de nuevo.
#   - alumnos: es el nombre de la tabla.
#
# Dentro de los parentesis van las columnas:
#   - id INTEGER PRIMARY KEY AUTOINCREMENT:
#       id es el identificador unico de cada fila (como un legajo).
#       INTEGER: tipo entero.
#       PRIMARY KEY: es la clave primaria, el campo principal que identifica cada fila.
#       AUTOINCREMENT: aumenta de 1 en 1 automaticamente, como un while con contador.
#   - nombre TEXT: columna de tipo texto.
#   - edad INTEGER: columna de tipo entero.
#
# Notas:
#   - SQL esta fuertemente tipeado: hay que especificar el tipo de cada columna
#     (INTEGER, TEXT, REAL, etc.). En Python no hace falta porque es poco tipeado.
#   - Se pone siempre entre tres comillas dobles para poder escribir varias lineas.
#   - Pueden haber tablas con los mismos datos pero no con el mismo nombre.
#   - INTEGER es entero en ingles.

cursor.execute(
    "INSERT INTO alumnos(nombre,edad) VALUES(?,?)",("Fede",91 )
)
# INSERT INTO: inserta datos en la tabla.
# alumnos(nombre,edad): las columnas donde voy a insertar.
# VALUES(?,?): los valores que voy a insertar.
#   Los signos de pregunta ? son placeholders (marcadores de posicion).
#   Se usan por temas de seguridad (evitan inyeccion SQL) y para que no haya errores.
# El segundo argumento es una tupla con los valores reales: ("Fede", 91).
#   Se pasan en el mismo orden que las columnas.

conexion.commit()
# commit es para enviar los cambios a la base de datos.
# Es parecido a un commit de GitHub, pero local.
# Si no haces commit, los cambios no se guardan.
# Solo se guardan los cambios cuando haces commit.
# Si cerras la conexion sin commit, los cambios se pierden.
# Si queres hacer modificaciones despues de cerrar, tenes que abrir otra conexion y volver a hacer commit.

cursor.execute("SELECT * FROM alumnos")
# SELECT * FROM alumnos: selecciona todas las columnas (*) de la tabla alumnos.
# Es la consulta basica para traer todos los registros.

for alumno in cursor.fetchall():
    # cursor.fetchall(): trae todos los resultados de la consulta.
    # fetchall significa "conseguir todo".
    # Recorre cada fila (cada alumno) que devolvio la consulta.
    print(alumno)
    # Muestra cada fila en la terminal.
    # Cada fila es una tupla con los valores de las columnas.

conexion.close()
# close: cierra la conexion con la base de datos.
# Es importante cerrarla para liberar recursos.