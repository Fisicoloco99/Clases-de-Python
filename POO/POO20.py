import tkinter as tk # type:ignore
import math #type : ignore
# Importa el modulo random para generar numeros aleatorios.
import random



# =============================================================================
# CODIGO COMENTADO - ADIVINA EL NUMERO CON TKINTER
# =============================================================================

# Genera un numero aleatorio entre 1 y 10 (inclusive) y lo guarda en 'numero'.
# Este numero es el que el jugador debe adivinar.
numero = random.randint(1, 10)

# Inicializa un contador de intentos en 0.
# Se usa 'global' dentro de la funcion para modificarlo.
cont = 0

# Funcion que se ejecuta al presionar el boton "Adivine el numero".
def comprobar():
    # Declara 'cont' como global para poder modificarla dentro de la funcion.
    global cont

    # Obtiene el texto del Entry, lo convierte a entero y lo guarda en 'num'.
    num = int(numero_eleccion.get())

    # Si el numero ingresado es igual al numero secreto y aun no se superaron 3 intentos...
    if num == numero and cont < 2 or cont == 2:
        # Muestra "Correcto!" en la etiqueta 'resultado'.
        resultado3.config(text="Correcto!")
        # Cierra la ventana principal (termina el juego).
        

    # Si el contador de intentos ya llego a 2 (es decir, ya se hicieron 3 intentos)...
    elif cont >= 2:
        # Muestra el mensaje de que se agotaron los intentos.
        resultado3.config(text="Agotaste tus 3 intentos")
        # Cierra la ventana.
        ventana3.destroy()

    # Si el numero ingresado es menor que el numero secreto y aun hay intentos...
    elif num < numero and cont < 3:
        # Muestra "Muy bajo!" 
        resultado3.config(text="Muy bajo!")
        # Incrementa el contador en 1.
        cont = cont + 1

    # Si el numero ingresado es mayor que el secreto y aun hay intentos...
    elif num > numero and cont < 3:
        # Muestra "Muy grande!"
        resultado3.config(text="Muy grande")
        # Incrementa el contador.
        cont = cont + 1

# ===============================================================
# CREACION DE LA VENTANA PRINCIPAL
# ===============================================================

# Crea la ventana principal.
ventana3 = tk.Tk()

# Asigna el titulo "Adivinar numero".
ventana3.title("Adivinar numero")

# Define el tamaño de la ventana (ancho x alto).
ventana3.geometry("1080x900")

# Campo de entrada (Entry) donde el usuario escribe su numero.
numero_eleccion = tk.Entry(ventana3)
numero_eleccion.pack()

# Boton que llama a la funcion 'comprobar' al hacer clic.
boton_adivinar = tk.Button(ventana3, text="Adivine el numero", command=comprobar)
boton_adivinar.pack()

# Boton para cerrar la ventana manualmente.
boton_salir = tk.Button(ventana3, text="...CERRANDO...", command=ventana3.destroy)
boton_salir.pack()

# Etiqueta (Label) que mostrara los mensajes (Correcto, Muy grande, etc.).
resultado3 = tk.Label(ventana3, text="Resultado")
resultado3.pack()

# Bucle principal que mantiene la ventana abierta y escucha eventos.
ventana3.mainloop()

# ============================================== OTRA FORMA ====================================================================
# (Este bloque es un comentario con otro enfoque de la funcion comprobar)
# def comprobar():
#     intento = int(entrada1.get())
#     if intento < numero_secreto:
#         resultado.config(text = "muy bajo")
#     elif intento > numero_secreto:
#         resultado.config(text = "muy grande")
#     else:
#         resultado.config(text = "Correcto")
# ==================================================== CLICKER ================================================================

# Variable global para contar los clics. Se inicializa en 0.
# Esta variable se usara para llevar la cuenta de cuantas veces se presiona el boton.
click = 0 
# fijarme que el ventana.destroy funcione aca (comentario del usuario)

# Funcion que se ejecuta al hacer clic en el boton o al llamarse con 'after'
def clicker():
    global click  # Indicamos que vamos a modificar la variable global 'click'
    click += 1    # Incrementamos el contador en 1 cada vez que se llama a la funcion

    # Actualiza el texto de la etiqueta 'resultado' con el valor actual de 'click'
    resultado4.config(text = f"{click}")

    if  click > 100:   # <-- Condicion: cuando el contador supera 100...
        click += 2     # <-- Se suman 2 adicionales (en total +3 en esta llamada)
        resultado4.config(text = f"{click}")  # Actualiza de nuevo la etiqueta

# ===============================================================
# Ventana principal
ventana4 = tk.Tk()                 # Crea la ventana
ventana4.title("Clicker")          # Pone el titulo en la barra
ventana4.geometry("1080x900")      # Define el tamaño de la ventana (ancho x alto)

# Programar la ejecucion automatica de la funcion 'clicker' cada 1000 milisegundos (1 segundo).
# Nota: 'after' solo ejecuta la funcion UNA VEZ despues de 1000 ms.
# Si quieres que se repita cada segundo, debes llamar a 'after' dentro de la funcion clicker.
#ventana.after(1000, clicker)   # <-- Esto solo ejecutara clicker una vez, al cabo de 1 segundo


# Boton para hacer clic manual
# Al presionarlo, ejecuta la funcion 'clicker'
boton_clicker = tk.Button(ventana4, text="Clicks", command=clicker)
boton_clicker.pack()   # Coloca el boton en la ventana

# Etiqueta que muestra el numero de clics
resultado4 = tk.Label(ventana4, text="Numero de clicks")
resultado4.pack()   # Coloca la etiqueta

# Inicia el bucle principal de la ventana (mantiene la ventana abierta)
ventana4.mainloop()

# NOTA: El codigo despues de mainloop() no se ejecuta hasta que se cierre la ventana.
# suma de a dos cuando llega a 100, que puede tener un boton que reste a 100 y le sume de a dos