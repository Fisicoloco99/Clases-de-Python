# ====================================================================================
# APUNTE DE CLASE - 10/9/2026
# TEMAS: Grid, eval(), Tuplas, Diccionarios de Tuplas, Ascensor con Tkinter
# ====================================================================================

# ====================================================================================
# 1. GRID (organizar widgets en filas y columnas)
# ====================================================================================
# Grid reemplaza a pack cuando queremos colocar los widgets en una cuadricula.
# Toma dos parametros principales:
#   - row: la fila donde va el widget (empieza en 0)
#   - column: la columna donde va el widget (empieza en 0)
# IMPORTANTE: dentro de una misma ventana o frame, NO se puede mezclar grid con pack.
# Si usas grid, todos los widgets de esa ventana deben usar grid.
# Si usas pack, todos deben usar pack.
#
# Ejemplo para hacer un boton con grid:
# tk.Button(ventana, text='2', command=poner_1).grid(row=0, column=0)
#
# Parametros utiles de grid:
#   - rowspan: cuantas filas ocupa el widget (por defecto 1)
#   - columnspan: cuantas columnas ocupa el widget (por defecto 1)
#   - padx: espacio horizontal alrededor del widget
#   - pady: espacio vertical alrededor del widget
#   - sticky: como se alinea el widget dentro de su celda ("n", "s", "e", "w", "ne", etc.)
#
# Ejemplo con columnspan (un boton que ocupa dos columnas):
# tk.Button(ventana, text="Limpiar").grid(row=3, column=0, columnspan=2)

# ====================================================================================
# 2. EVAL (evaluar expresiones escritas como texto)
# ====================================================================================
# eval() toma un string y lo ejecuta como si fuera codigo Python.
# Es muy util para calculadoras: el usuario escribe "7+3*2" y eval() devuelve 13.
#
# Dato interesante:
# n = float(entrada.get())       # Conversion a numero (solo si es un numero simple)
# resultado = eval(n)            # ERROR: eval espera un string, no un float
# Lo correcto es:
#   expresion = entrada.get()    # Obtenemos el texto tal cual
#   resultado = eval(expresion)  # eval evalua ese texto
#   entrada.delete(0, tk.END)    # Borramos el Entry
#   entrada.insert(0, resultado) # Insertamos el resultado en el Entry
#
# CUIDADO: eval() es peligroso si el usuario escribe codigo malicioso.
# Para una calculadora casera esta bien, pero en produccion no se usa.
# Alternativas seguras: usar un parser propio o la libreria "ast".

# ====================================================================================
# 3. TUPLAS (estructura de datos ordenada e inmutable)
# ====================================================================================
# Las tuplas son como las listas PERO:
#   - Son ORDENADAS: los elementos tienen un orden fijo.
#   - Son INMUTABLES: no se pueden modificar despues de creadas.
#   - Se definen con parentesis: (elemento1, elemento2, ...)
#
# Ejemplo:
persona = ("fede", 60, 1.20)  # Esto es una tupla con 3 elementos (str, int, float)

# Acceder a un elemento (igual que en las listas, con indices):
print(persona[2])  # Imprime 1.20 (el tercer elemento, indice 2)

# Las tuplas son mas seguras porque no se pueden modificar por accidente.
# Se usan para datos que NO deben cambiar: coordenadas, fechas, colores, legajos, etc.

# Se puede acceder a un elemento y guardarlo en otra estructura:
personas = []                    # Creo una lista vacia
personas.append(persona[0])      # Agrego el primer elemento de la tupla a la lista
print(personas)                  # Imprime ['fede']

# ====================================================================================
# 4. DICCIONARIO DE TUPLAS
# ====================================================================================
# Se puede crear un diccionario cuyos valores sean tuplas.
# Es util para guardar datos que no cambian pero que estan asociados a una clave.
#
# Ejemplo:
# legajos = {
#     1001: ("Juan Perez", "Programador", 50000),
#     1002: ("Ana Lopez", "Disenadora", 45000),
#     1003: ("Luis Gomez", "Tester", 40000)
# }
# print(legajos[1001])            # Imprime la tupla completa
# print(legajos[1001][0])         # Imprime solo el nombre

# ====================================================================================
# 5. CUANDO USAR TUPLAS
# ====================================================================================
# - Cuando los datos NO deben cambiar (constantes, configuraciones).
# - Cuando queres que el acceso sea mas rapido que una lista.
# - Cuando queres proteger datos sensibles (porque no se pueden modificar).
# - Para representar cosas como:
#       * Coordenadas: (x, y)
#       * Fechas: (dia, mes, anio)
#       * Colores RGB: (255, 0, 0)
#       * Datos de una persona: (nombre, edad, altura)
#
# NO se agregan mas datos a una tupla. Si necesitas mas datos, creas una nueva tupla.
# Ejemplo:
var1 = "dato1"
var2 = "dato2"
var3 = "dato3"
persona2 = (var1, var2, var3)  # Nueva tupla con 3 variables

# ====================================================================================
# 6. EJEMPLO PRACTICO: ASCENSOR CON TKINTER
# ====================================================================================
import tkinter as tk  # Importo la libreria para interfaces graficas

# Creo la ventana principal
ventana = tk.Tk()
ventana.title('Ascensor')
ventana.geometry('600x400')

# Creo el label donde voy a mostrar los mensajes
mensaje = tk.Label(ventana, text='')
mensaje.grid(row=0, column=0, columnspan=3, pady=10)  # Ocupa 3 columnas
# ============================================================
# FUNCION QUE MANEJA LOS BOTONES
# ============================================================
def botones(boton):
    # Si el boton es cualquiera de los validos, muestro su texto
    if boton == '1':
        mensaje.config(text=f"{boton}")
    elif boton == '2':
        mensaje.config(text=f"{boton}")
    elif boton == '3':
        mensaje.config(text=f"{boton}")
    elif boton == '4':
        mensaje.config(text=f"{boton}")
    elif boton == '5':
        mensaje.config(text=f"{boton}")
    elif boton == '6':
        mensaje.config(text=f"{boton}")
    elif boton == '7':
        mensaje.config(text=f"{boton}")
    elif boton == '8':
        mensaje.config(text=f"{boton}")
    elif boton == '9':
        mensaje.config(text=f"{boton}")
    elif boton == '<>':       # Subir
        mensaje.config(text='Abriendo puertas')
    elif boton == '><':       # Bajar
        mensaje.config(text='Cerrando puertas')
    elif boton == 'EMERGENCIA':
        mensaje.config(text='EMERGENCIA! Los operadores pronto se comunicaran con usted. Permanezca tranquilo')
    else:
        mensaje.config(text='Operacion invalida! Presione un boton valido!')

# ============================================================
# CREACION DE LOS BOTONES
# ============================================================
# Cada boton usa lambda para pasar su texto como argumento a la funcion botones().
# Sin lambda, Python ejecutaria la funcion al crear el boton, no al presionarlo.
# ============================================================
# CREACION DE LOS BOTONES CON GRID (3 columnas x 4 filas)
# ============================================================
# Fila 1: botones 1, 2, 3
tk.Button(ventana, text="1", command=lambda: botones('1'), width=5, height=2).grid(row=1, column=0, padx=5, pady=5)
tk.Button(ventana, text="2", command=lambda: botones('2'), width=5, height=2).grid(row=1, column=1, padx=5, pady=5)
tk.Button(ventana, text="3", command=lambda: botones('3'), width=5, height=2).grid(row=1, column=2, padx=5, pady=5)

# Fila 2: botones 4, 5, 6
tk.Button(ventana, text="4", command=lambda: botones('4'), width=5, height=2).grid(row=2, column=0, padx=5, pady=5)
tk.Button(ventana, text="5", command=lambda: botones('5'), width=5, height=2).grid(row=2, column=1, padx=5, pady=5)
tk.Button(ventana, text="6", command=lambda: botones('6'), width=5, height=2).grid(row=2, column=2, padx=5, pady=5)

# Fila 3: botones 7, 8, 9
tk.Button(ventana, text="7", command=lambda: botones('7'), width=5, height=2).grid(row=3, column=0, padx=5, pady=5)
tk.Button(ventana, text="8", command=lambda: botones('8'), width=5, height=2).grid(row=3, column=1, padx=5, pady=5)
tk.Button(ventana, text="9", command=lambda: botones('9'), width=5, height=2).grid(row=3, column=2, padx=5, pady=5)

# Fila 4: subir, bajar, emergencia
tk.Button(ventana, text="<>", command=lambda: botones('<>'), width=5, height=2).grid(row=4, column=0, padx=5, pady=5)
tk.Button(ventana, text="><", command=lambda: botones('><'), width=5, height=2).grid(row=4, column=1, padx=5, pady=5)
tk.Button(ventana, text="EMERGENCIA", command=lambda: botones('EMERGENCIA'), width=10, height=2).grid(row=4, column=2, padx=5, pady=5)

ventana.mainloop()
# Bucle principal que mantiene la ventana abierta
