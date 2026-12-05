# ejercicio Hacer una empresa con 2 objetos
# clase empleado, sucursal,
# empleados id, nombre, apellido,direccion,cargo
# empelados en una tabla
# surcursal tabla
# surcusal, nombre sucursal, id sucursal

# Primero sin objetos y despues con objetos
import sqlite3
# creo la conexion y el cursor
conexion = sqlite3.connect("Wallmart.db")
cursor = conexion.cursor()
# Creo la tabla
cursor.execute(""" CREATE TABLE IF NOT EXISTS empleados(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nombre TEXT NOT NULL,
apellido TEXT NOT NULL,
direccion TEXT NOT NULL,
cargo TEXT NOT NULL,
sucursal INTEGER
)
""")

conexion.commit()

cursor.execute(""" CREATE TABLE IF NOT EXISTS sucursal(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nombre TEXT NOT NULL,
direccion TEXT NOT NULL)
""")
conexion.commit()

# Ahora creo las funciones
def crear_expediente():
    print("Ha escogido CREAR EXPEDIENTE NUEVO DEL EMPLEADO")
    nombre    = input('Escriba el nombre del empleado que quiere agregar')
    apellido  = input("Escriba el apellido del empleado que quiere agregar")
    direccion = input("Escriba la direccion del empleado que quiere agregar")
    cargo     = input("Escriba el cargo del empleado que quiere agregar")
    sucursal  = int(input( "Escriba el ID de la sucursal que quiere agregar"))
    if nombre == "" or apellido == "" or direccion == "" or cargo == "" or sucursal == "":
        print("Complete todos los campos")
        return
    else:
        cursor.execute("INSERT INTO empleados(nombre,apellido,direccion,cargo,sucursal) VALUES (?,?,?,?,?)",(nombre,apellido,direccion,cargo,sucursal))
        conexion.commit()

def mostrar_expedientes():
    print('Ha escogido MOSTRAR EXPEDIENTES')
    cursor.execute("SELECT * FROM  empleados") # Aca para que lo seleccione
    empleados = cursor.fetchall()# Aca lo lee
    if not empleados:
        print("No hay empleados")
        return
    texto = "--- EMPLEADOS ---\n"
    for empleado in empleados:
        texto += f"Apellido:{empleado[2]}"+f"Nombre:{empleado[1]}" +f"Direccion:{empleado[3]}" + f"Cargo:{empleado[4]}" + f"Sucursal:{empleado[5]}"
    print(texto) # Aca muestra los datos del empleado

def vaciar_expedientes():
    print('Ha escogido VACIAR EXPEDIENTES')
    cursor.execute("DROP TABLE empleados")
    conexion.commit()
    print("Todos los alumnos fueron eliminados")

def modificar_expediente():
    print('Ha escogido MODIFICAR EXPEDIENTE DE ALUMNO')
    print("Ingrese el ID del empleado para modificarlo")
    id_verificar = int(input('Escriba el ID del empleado'))
    if id_verificar =="":
        print("Esta vacio! Escriba algo!")
        return
    if id_verificar == id:
    # Ahora tomo los datos de todo lo que escribi
        nombre    = input('Escriba el nombre del empleado que quiere modificar')
        apellido  = input("Escriba el apellido del empleado que quiere modificar")
        direccion = input("Escriba la direccion del empleado que quiere modificar")
        cargo     = input("Escriba el cargo del empleado que quiere modificar")
        sucursal  = int(input( "Escriba el ID de la sucursal que quiere modificar"))
        cursor.execute(" UPDATE usuarios SET nombre = ?,apellido = ? , edad = ?, turno = ? WHERE dni = ? ",(nombre,apellido,direccion,cargo,sucursal))
        conexion.commit()
        print("Alumno modificado correctamente")

def eliminar_expediente():
    print("Ha escogido ELIMINAR EXPEDIENTE")
    id_verificar    = int(input("Escriba el ID del empleado que desea eliminar"))
    if id_verificar ==id:
        cursor.execute("DELETE FROM empleados WHERE id =?"(id_verificar,))
        empleado = cursor.fetchone()
        for e in empleado:
            print(e)
        cursor.commit()
        if not empleado:
            print("No hay expedientes de ese alumno")
            return
    else:
        print("Escriba el ID correcto")

def mostrar_sucursal():
    print('Ha escogido MOSTRAR SUCURSALES')
    cursor.execute("SELECT * FROM  sucursal") # Aca para que lo seleccione
    sucursales = cursor.fetchall() # Aca lo lee
    if not sucursales:
        print("No hay empleados")
        return
    texto = "--- EMPLEADOS ---\n"
    for i in sucursales:
        texto += f"Nombre:{i[1]}" +f"Id:{i[0]}" + f"direccion:{i[2]}"
    print(texto) # Aca muestra los datos del empleado

def modificar_sucursal():
    print('Ha escogido MODIFICAR EXPEDIENTES DE SUCURSAL')
    print("Ingrese el ID de la sucursal para modificarlo")
    id_verificar    = int(input('Escriba el ID de la sucusal'))
    if id_verificar =="":
        print("Esta vacio! Escriba algo!")
        return
    if id_verificar == id:
    # Ahora tomo los datos de todo lo que escribi
        nombre    = input('Escriba el nombre del empleado que quiere modificar')
        direccion = input("Escriba la direccion del empleado que quiere modificar")
        sucursal  = int(input( "Escriba el ID de la sucursal que quiere modificar"))
        cursor.execute(" UPDATE usuarios SET nombre = ?,direccion = ?,sucursal = ? WHERE nombre= ? ,direccion  = ?, sucursal = ? ",(nombre,direccion,sucursal))
        conexion.commit()
        print("Sucursal modificada correctamente")

def eliminar_sucusal():
    print("Ha escogido ELIMINAR EXPEDIENTES DE LA SUCURSAL")
    id_verificar    = int(input("Escriba el ID de la sucursal que desea eliminar"))
    if id_verificar =="":
        print("Esta vacio!Escriba algo!")
        return
    else:
        cursor.execute("DELETE FROM sucursales WHERE id =?"(id_verificar,))
        sucursales = cursor.fetchone()
        for e in sucursales:
            print(e)
        cursor.commit()
        if not sucursales:
            print("No hay expedientes de esa sucursal")
            return

def vaciar_archivos_sucursales():
    print('Ha escogido VACIAR EXPEDIENTES DE SUCURSAL')
    cursor.execute("DROP TABLE sucursales")
    conexion.commit()
    print("Todos los archivos de las sucursal fueron eliminados")


def menu():
    print("*"*30)
    print("MENU")
    print("1.CREAR EXPEDIENTES")
    print("2.MOSTRAR EXPEDIENTES")
    print("3.ELIMINAR EXPEDIENTES")
    print("4.MODIFICAR EXPEDIENTE")
    print("5.VACIAR EXPEDIENTES")
    print("6.VER SUCURSALES")
    print("7.MODIFICAR DATOS DE SUCURSAL")
    print("8. ELIMINAR DATOS DE SUCURSAL")
    print("9. VACIAR ARCHIVOS DE SUCURSALES")
    print("10.SALIR")
    print("*"*30)



while True:
    menu()
    op = int(input('Escriba la operacion mostrada en el menu'))
    if op ==1:
        crear_expediente()
    elif op ==2:
        mostrar_expedientes()
    elif op ==3:
        eliminar_expediente()
    elif op ==4:
        modificar_expediente()
    elif op ==5:
        vaciar_expedientes()
    elif op == 6:
        mostrar_sucursal()
    elif op ==7:
        modificar_sucursal()
    elif op ==8:
        eliminar_sucusal()
    elif op == 9:
        vaciar_archivos_sucursales()
    elif op ==10:
        print("Adios!")
        break
    else:
        print("Opcion incorrecta! Escriba alguna opcion invalida")
