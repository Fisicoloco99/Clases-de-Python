import sqlite3

conexion = sqlite3.connect("Calificaciones.db")
cursor = conexion.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

def crear_tablas():
    # 1. Primero creamos la tabla de estudiantes (el padre)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL
    )
    """)
    
    # 2. Despues creamos la de calificaciones (el hijo), que apunta al padre
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS calificaciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nota INTEGER,
        estudiante_id INTEGER,
        FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id) ON DELETE CASCADE
    )
    """)
    conexion.commit()

def vaciar_y_crear_tablas():
    print('Ha escogido VACIAR Y CREAR NUEVA BASE')
    # Para borrar tablas con relaciones, primero borras los hijos y despues los padres
    cursor.execute("DROP TABLE IF EXISTS calificaciones")
    cursor.execute("DROP TABLE IF EXISTS estudiantes")
    conexion.commit()
    print("CREANDO NUEVA BASE DE DATOS")
    crear_tablas()
    print("BASE DE DATOS CREADA!")

def añadir_estudiante_y_calificacion():
    print("Ha seleccionado AÑADIR ESTUDIANTE Y CALIFICACION")
    
    # 1. Pedimos los datos del estudiante
    nombre = input('Escriba el nombre del estudiante: ')
    
    # 2. Guardamos al estudiante y obtenemos su ID automatico
    cursor.execute("INSERT INTO estudiantes (nombre) VALUES (?)", (nombre,))
    id_estudiante = cursor.lastrowid # ESTO OBTIENE EL ID QUE SE ACABA DE CREAR
    
    # 3. Pedimos la calificacion
    nota = int(input("Escriba de forma numerica la calificacion: "))
    
    # 4. Insertamos la calificacion usando el ID del estudiante que acabamos de crear
    cursor.execute("INSERT INTO calificaciones (nota, estudiante_id) VALUES (?, ?)", (nota, id_estudiante))
    conexion.commit()
    
    print("Estudiante y calificacion agregados correctamente")
    
    # 5. Mostramos la relacion usando INNER JOIN
    cursor.execute("""
    SELECT estudiantes.nombre, calificaciones.nota
    FROM estudiantes
    INNER JOIN calificaciones ON estudiantes.id = calificaciones.estudiante_id
    """)
    for est, cal in cursor.fetchall():
        print(f"Estudiante: {est} | Calificacion: {cal}")

def mostrar_estudiante_calificaciones():
    print('Ha escogido MOSTRAR CALIFICACIONES')
    
    # Usamos JOIN para unir las dos tablas
    cursor.execute("""
    SELECT estudiantes.id, estudiantes.nombre, calificaciones.nota
    FROM estudiantes
    LEFT JOIN calificaciones ON estudiantes.id = calificaciones.estudiante_id
    """)
    
    resultados = cursor.fetchall()
    if not resultados:
        print("No hay estudiantes registrados")
        return
        
    print("--- ESTUDIANTES Y SUS CALIFICACIONES ---")
    for fila in resultados:
        id_est = fila[0]
        nombre = fila[1]
        nota = fila[2] if fila[2] is not None else "Sin nota"
        print(f"ID: {id_est} | Nombre: {nombre} | Calificacion: {nota}")

def vaciar_archivos_estudiantes():
    print('Ha escogido VACIAR EXPEDIENTES DE ESTUDIANTES')
    # Al tener ON DELETE CASCADE en la tabla calificaciones, 
    # si borras un estudiante, sus calificaciones se borran solas. Magico.
    cursor.execute("DELETE FROM estudiantes")
    conexion.commit()
    print("Todos los estudiantes y sus calificaciones fueron eliminados")

def menu():
    print("*"*30)
    print("MENU")
    print("0.VACIAR Y CREAR TABLAS")
    print("1.MOSTRAR ESTUDIANTE Y CALIFICACIONES")
    print("2.VACIAR ESTUDIANTES")
    print("3.AÑADIR NUEVO ESTUDIANTE Y CALIFICACION")
    print("4.SALIR")
    print("*"*30)

# --- PROGRAMA PRINCIPAL ---
crear_tablas() # Aseguramos que las tablas existan al arrancar

while True:
    menu()
    try:
        op = int(input('Escriba la operacion mostrada en el menu: '))
    except ValueError:
        print("Por favor, escriba un numero valido.")
        continue

    if op == 0:
        vaciar_y_crear_tablas()
    elif op == 1:
        mostrar_estudiante_calificaciones()
    elif op == 2:
        vaciar_archivos_estudiantes()
    elif op == 3:
        añadir_estudiante_y_calificacion()
    elif op == 4:
        print("Adios!")
        break # Corta el bucle
    else:
        print("Opcion incorrecta!")

# Esto va AFUERA del bucle, una vez que se elige la opcion 4
conexion.close()