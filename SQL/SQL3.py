# Creo el objeto para poder hacer todo
#0. Importo las librerias/modulos
import sqlite3
import tkinter as tk
#1.Creo la clase
class Estudiante:
    def __init__(self,nombre,apellido,edad,dni,turno):
        self.nombre   = nombre
        self.apellido = apellido
        self.edad     = edad
        self.dni      = dni
        self.turno    = turno
    def mostrar_datos(self):
        return f"El estudiante de nombre y apellido {self.nombre}{self.apellido}, edad {self.edad} años, DNI {self.dni} y el turno asignado es {self.turno}"
#2. Creo la conexion con la base de datos
conexion = sqlite3.connect("Escuela_datos.db")
cursor = conexion.cursor()
#3. Creo la tabla
cursor.execute(""" CREATE TABLE IF NOT EXISTS usuarios(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nombre TEXT NOT NULL,
apellido TEXT NOT NULL,
edad INTEGER,
dni INTEGER,
turno TEXT NOT NULL
)
""")
conexion.commit()
#4. Creo la ventana
ventana = tk.Tk()
ventana.title('Base de datos Escuela')
ventana.geometry('800x800')
#5. Creo el label
resultado = tk.Label(ventana,text ="")
resultado.pack()
#6. Creo las entradas, o sea, debo ingresar los datos nombre,apellido,edad,dni,turno
tk.Label(ventana,text="Escriba el nombre del estudiante").pack()
tk.Label(ventana, text="Nombre:").pack()
entrada_nombre = tk.Entry(ventana)
entrada_nombre.pack()
tk.Label(ventana,text="Escriba el apellido del estudiante").pack()
tk.Label(ventana, text="Apellido:").pack()
entrada_apellido = tk.Entry(ventana)
entrada_apellido.pack()
tk.Label(ventana,text="Escriba la edad del estudiante").pack()
tk.Label(ventana, text="Edad:").pack()
entrada_edad = tk.Entry(ventana)
entrada_edad.pack()
tk.Label(ventana,text="Escriba el DNI del estudiante").pack()
tk.Label(ventana, text="DNI:").pack()
entrada_dni = tk.Entry(ventana)
entrada_dni.pack()
tk.Label(ventana,text="Escriba el turno del estudiante").pack()
tk.Label(ventana, text="Turno:").pack()
entrada_turno = tk.Entry(ventana)
entrada_turno.pack()
#7. Ahora creo las funciones
def mostrar_expedientes():
    resultado.config(text='Ha escogido MOSTRAR EXPEDIENTES')
    cursor.execute("SELECT * FROM  usuarios") #aca para que lo seleccione
    usuarios = cursor.fetchall() #aca lo lee
    if not usuarios:
        resultado.config(text="No hay usuarios")
        return 
    
    texto = "--- ALUMNOS ---\n"
    for usuario in usuarios:
        # u = (id, nombre, apellido, edad, dni, turno)
        texto += f"Apellido:{usuario[2]}"+f"Nombre:{usuario[1]}" +f"Edad:{usuario[3]}" + f"DNI:{usuario[4]}" + f"Turno:{usuario[5]}"
    resultado.config(text=texto) #aca muestra los datos del estudiante
def vaciar_expedientes():
    resultado.config(text='Ha escogido VACIAR EXPEDIENTES')
    cursor.execute("DROP TABLE usuarios")
    conexion.commit()
    resultado.config(text="Todos los alumnos fueron eliminados")
def modificar_expediente():
    resultado.config(text='Ha escogido MODIFICAR EXPEDIENTE DE ALUMNO')
    dni= entrada_dni.get()
    if dni =="":
        resultado.config(text="Esta vacio!Escriba algo!")
        return
    dni = int(dni)
    cursor.execute("SELECT * FROM usuarios WHERE dni = ?",(dni,))
    alumno = cursor.fetchone()

    if not alumno:
        resultado.config(text="No hay expedientes de ese alumno")
        return
    #ahora tomo los datos de todo lo que escribi
    nombre = entrada_nombre.get()
    apellido = entrada_apellido.get()
    edad = int(entrada_edad.get())
    turno = entrada_turno.get()
    cursor.execute(" UPDATE usuarios SET nombre = ?,apellido = ? , edad = ?, turno = ? WHERE dni = ? ",(nombre,apellido,edad,turno,dni))
    conexion.commit()
    resultado.config(text="Alumno modificado correctamente")
def crear_expediente():
    resultado.config(text="Ha escogido CREAR EXPEDIENTE NUEVO")
    nombre = entrada_nombre.get()
    apellido = entrada_apellido.get()
    edad = entrada_edad.get()   
    dni = entrada_dni.get()     
    turno = entrada_turno.get()
    # Valido que no esten vacios
    if nombre == "" or apellido == "" or turno == "" or dni == "" or edad == "":
        resultado.config(text="Complete todos los campos")
        return
    edad = int(edad)
    dni = int(dni)
    alumno = Estudiante(nombre,apellido,edad,dni,turno)
    cursor.execute("INSERT INTO usuarios(nombre,apellido,edad,dni,turno) VALUES (?,?,?,?,?)",(alumno.nombre,alumno.apellido,alumno.edad,alumno.dni,alumno.turno))
    conexion.commit()
    resultado.config(text=f"Alumno agregado:{alumno.mostrar_datos()}")
def eliminar_expediente():
    resultado.config(text="Ha escogido ELIMINAR EXPEDIENTE")
    dni= entrada_dni.get()
    if dni =="":
        resultado.config(text="Esta vacio!Escriba algo!")
        return   
    dni = int(dni)
    cursor.execute("SELECT * FROM usuarios WHERE dni = ?",(dni,))  
    alumno = cursor.fetchone()  

    if not alumno:
        resultado.config(text="No hay expedientes de ese alumno")
        return
    cursor.execute("DELETE FROM usuarios WHERE dni = ?",(dni,))   
    conexion.commit()
    resultado.config(text="Alumno eliminado correctamente")

def crear_nueva_base_de_datos():
    resultado.config(text="Ha escogido CREAR NUEVA BASE DE DATOS")
    cursor.execute("DROP TABLE IF EXISTS usuarios")
    cursor.execute(""" CREATE TABLE IF NOT EXISTS usuarios(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nombre TEXT NOT NULL,
apellido TEXT NOT NULL,
edad INTEGER,
dni INTEGER,
turno TEXT NOT NULL
)
""")
    conexion.commit()

def salir():
    resultado.config(text="SALIR")
    conexion.close()
    ventana.destroy()

#7.Ahora creo los botones
boton1 = tk.Button(ventana,text="MOSTRAR EXPEDIENTES",command=mostrar_expedientes)
boton1.pack()
boton2 = tk.Button(ventana,text="VACIAR EXPEDIENTES",command=vaciar_expedientes)
boton2.pack()
boton3 = tk.Button(ventana,text = "MODIFICAR EXPEDIENTE DE ALUMNO",command=modificar_expediente)
boton3.pack()
boton4 = tk.Button(ventana,text="CREAR NUEVO EXPEDIENTE",command=crear_expediente)
boton4.pack()
boton5 = tk.Button(ventana,text="ELIMINAR EXPEDIENTE",command= eliminar_expediente)
boton5.pack()
boton6 = tk.Button(ventana,text="CREAR NUEVA BASE DE DATOS",command = crear_nueva_base_de_datos)
boton6.pack()
boton7 = tk.Button(ventana,text="SALIR",command = salir)
boton7.pack()
ventana.mainloop()
