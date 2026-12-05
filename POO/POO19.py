# =============================================================================
# CODIGO COMENTADO LINEA POR LINEA - GESTOR DE TAREAS CON TKINTER
# =============================================================================
# Importa el modulo tkinter y lo renombra como 'tk' para escribir menos.
import tkinter as tk

# -----------------------------------------------------------------------------
# FUNCIONES
# -----------------------------------------------------------------------------

# Funcion que se ejecuta al presionar el boton "Agregar".
def agregar_tarea():
    # Obtiene el texto escrito en el campo de entrada (Entry).
    tarea = entrada.get()
    # Inserta esa tarea al final de la lista (Listbox).
    # tk.END es una constante que indica la ultima posicion.
    lista.insert(tk.END, tarea)

# Funcion que se ejecuta al presionar el boton "Eliminar".
def eliminar():
    # Obtiene la posicion (indice) del elemento seleccionado en la lista.
    # curselection() devuelve una tupla con los indices seleccionados.
    matar_tarea = lista.curselection()
    # Si hay algun elemento seleccionado (la tupla no está vacia)...
    if matar_tarea:
        # Elimina el elemento en la posicion indicada (el primero de la tupla).
        lista.delete(matar_tarea[0])

# -----------------------------------------------------------------------------
# CREACION DE LA VENTANA PRINCIPAL
# -----------------------------------------------------------------------------

# Crea la ventana principal de la aplicacion.
# tk.Tk() devuelve un objeto ventana que es el contenedor principal.
ventana = tk.Tk()  # funciona como un objeto

# Asigna un titulo a la ventana (aparece en la barra superior).
ventana.title("Tareas")

# Define el tamaño de la ventana en pixeles: ancho x alto.
ventana.geometry("1890x980")  # el tamaño de la ventana

# -----------------------------------------------------------------------------
# COMPONENTES DE LA INTERFAZ
# -----------------------------------------------------------------------------

# --- Campo de entrada (Entry) ------------------------------------------------

# Crea un campo de texto donde el usuario puede escribir.
# El primer argumento indica la ventana a la que pertenece.
entrada = tk.Entry(ventana)
# Aqui se explica: Entry es un control para ingreso de datos.
# Se genera en esa ventana. Puedes crear varias ventanas.
# Si quieres agregar un boton o funcion a una ventana especifica,
# debes indicarlo al crearlo. Entry es como un "print visual" para escribir.

# Coloca el Entry en la ventana usando el gestor de geometria pack().
# pack() organiza los componentes uno debajo de otro por defecto.
# IMPORTANTE: pack() se ejecuta antes de mainloop().
entrada.pack()

# --- Boton "Agregar" ---------------------------------------------------------

# Crea un boton que muestra el texto "Presione aqui".
# Al hacer clic, ejecuta la funcion agregar_tarea (command).
boton = tk.Button(ventana, text="Presione aqui", command=agregar_tarea)
# Coloca el boton en la ventana con pack().
boton.pack()

# --- Boton "Eliminar" --------------------------------------------------------

# Crea un segundo boton para eliminar tareas.
boton_eliminar = tk.Button(ventana, text="Eliminar, presione aqui", command=eliminar)
# Coloca este boton tambien con pack().
boton_eliminar.pack()

# Lineas comentadas que muestran otras formas de posicionar el boton:
# boton_eliminar.grid(row = 0)       # Usando grid (filas/columnas)
# boton_eliminar.pack(side="left")   # pack con alineacion a la izquierda
# boton_eliminar.place(x=199, y=50)  # place con coordenadas absolutas

# --- Lista (Listbox) ---------------------------------------------------------

# Crea una lista visual donde se mostrarán las tareas agregadas.
# Pertenece a la ventana principal.
lista = tk.Listbox(ventana)
# Coloca la lista con pack().
lista.pack()

# -----------------------------------------------------------------------------
# BUCLE PRINCIPAL DE LA APLICACIoN
# -----------------------------------------------------------------------------

# mainloop() es el bucle infinito que mantiene la ventana abierta.
# Escucha eventos (clics, teclas, etc.) y actualiza la interfaz.
# Todo lo que este DESPUES de mainloop() NO se ejecutará hasta que
# la ventana se cierre, y normalmente no se usa para codigo que debe correr
# mientras la ventana está activa.
ventana.mainloop()

# -----------------------------------------------------------------------------
# CoDIGO FUERA DE LUGAR (NO SE EJECUTA COMO SE ESPERA)
# -----------------------------------------------------------------------------

# Las siguientes lineas están despues de mainloop(), por lo que
# solo se ejecutarian cuando la ventana se cierre (y en ese momento
# la ventana ya no existe, por lo que darian error).
# Además, están incompletas para una calculadora.

# Comentario: "Hacer una calculadora que sume, reste, 2 cajas una que ingrese numeros"
# Para mostrar un resultado hay que hacer:

# Esto crea una etiqueta (Label) pero está despues de mainloop,
# y además la variable 'ventana' aun existe pero la ventana está cerrada.
# Este codigo no se ejecuta correctamente en el flujo normal.
resultado = tk.Label(ventana, text="Resultado:")

# -----------------------------------------------------------------------------
# FUNCIONES
# -----------------------------------------------------------------------------

# Funcion que se ejecuta al presionar el boton "Sumar".
def sumar():
    # Obtiene el texto del primer campo de entrada y lo convierte a float.
    # float() convierte el texto a numero decimal (permite decimales).
    numero1 = float(num1.get())
    # Obtiene el texto del segundo campo de entrada y lo convierte a float.
    numero2 = float(num2.get())
    # Actualiza el texto de la etiqueta 'resultado'.
    # config() cambia las propiedades del widget. Aqui cambiamos 'text'.
    # f-string para construir el mensaje con el resultado de la suma.
    resultado.config(text = f"resultado:{numero1 + numero2}")
    # Nota: resultado es una variable que hace referencia a un Label.
    # Es como un return visual: el texto que tiene adentro se puede cambiar.

# -----------------------------------------------------------------------------
# CREACION DE LA VENTANA PRINCIPAL
# -----------------------------------------------------------------------------

# Crea la ventana principal de la aplicacion.
# tk.Tk() devuelve un objeto ventana que es el contenedor principal.
ventana = tk.Tk()  # funciona como un objeto

# Asigna un titulo a la ventana (aparece en la barra superior).
ventana.title("Calculadora")

# Define el tamaño de la ventana en pixeles: ancho x alto.
ventana.geometry("1890x980")

# -----------------------------------------------------------------------------
# COMPONENTES DE LA INTERFAZ
# -----------------------------------------------------------------------------

# --- Campos de entrada (Entry) para los numeros ------------------------------

# Crea el primer campo de texto para ingresar el primer numero.
num1 = tk.Entry(ventana)
# Crea el segundo campo de texto para ingresar el segundo numero.
num2 = tk.Entry(ventana)

# Coloca el primer campo en la ventana usando pack().
# pack() organiza los componentes uno debajo de otro por defecto.
num1.pack()
# Coloca el segundo campo.
num2.pack()

# --- Boton para sumar --------------------------------------------------------

# Crea un boton que muestra el texto "Presione aqui".
# Al hacer clic, ejecuta la funcion sumar (command).
boton = tk.Button(ventana, text="Presione aqui", command=sumar)
# Coloca el boton en la ventana con pack().
boton.pack()

# --- Etiqueta (Label) para mostrar el resultado ------------------------------

# Crea una etiqueta que inicialmente muestra "Resultado:".
# Esta etiqueta se actualizara con el resultado de la suma.
resultado = tk.Label(ventana, text="Resultado:")
# Coloca la etiqueta con pack().
resultado.pack()

# Linea comentada que muestra otra forma de posicionar con grid:
# resultado.grid(row = 3, column = 0)

# --- Lista (Listbox) - NO SE USA EN ESTA VERSION -----------------------------

# Esta parte crea una lista vacia, pero no se usa para nada en la calculadora.
# Parece un resto de otro codigo (quizas el gestor de tareas anterior).
# Se puede eliminar sin afectar la funcionalidad.
lista = tk.Listbox(ventana)
lista.pack()

# -----------------------------------------------------------------------------
# BUCLE PRINCIPAL DE LA APLICACION
# -----------------------------------------------------------------------------

# mainloop() es el bucle infinito que mantiene la ventana abierta.
# Escucha eventos (clics, teclas, etc.) y actualiza la interfaz.
ventana.mainloop()

#aca iria el codigo de la calculadora_cientifica.py que hice
