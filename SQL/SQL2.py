import sqlite3
conexion=sqlite3.connect("mi_base_de_datos.db")
cursor=conexion.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS
usuarios(id INTEGER PRIMARY KEY AUTOINCREMENT,
nombre TEXT NOT NULL,
edad INTEGER)""")
conexion.commit()
nombre=input("ingrese nombre")
edad=int(input("ingrese edad"))
cursor.execute("INSERT INTO usuarios (nombre,edad) VALUES (?,?)", (nombre,edad))
conexion.commit()
cursor.execute("SELECT * FROM usuarios")
usuarios=cursor.fetchall()
for usuario in usuarios:
    print(usuario)
cursor.execute("UPDATE usuarios SET edad = ? WHERE id = ?", (90,2))
conexion.commit()
cursor.execute("SELECT * FROM usuarios")
usuarios=cursor.fetchall()
for usuario in usuarios:
    print(usuario)
cursor.execute("DELETE FROM usuarios WHERE nombre = ?",("alex",))
conexion.commit()
conexion.close()