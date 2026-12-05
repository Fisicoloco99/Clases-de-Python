import tkinter as tk
import random
from tkinter import messagebox #NO LO USAMOS
# ============================================================
# PROYECTO 1: SISTEMA BANCARIO (VERSION CONSOLA)
# ============================================================

# DATOS DE ACCESO (usuario y contraseña fijos)
usuario_valido = 'BancoGalicia26'
contrasenia_valida = 2026

class CuentaBancaria:
    #Clase que representa una cuenta bancaria.
    #Tiene saldo, titular y métodos para operar
    def __init__(self, saldo, titular):
        # self.saldo: dinero disponible en la cuenta
        self.saldo = saldo
        # self.titular: nombre del dueño de la cuenta
        self.titular = titular

    def loguear_usuario(self):
        
        #Pide usuario y contraseña por consola.
        #Da 3 intentos. Si falla, bloquea la sesión.
        
        intentos = 0
        while intentos < 3:
            # Pido los datos por consola (input)
            usser = input('Ingrese su usuario: ')
            password = int(input('Ingrese su contraseña numericamente: '))
            
            # Si no escribio nada en alguno de los campos
            if usser == "" or password == "":
                print('No ha ingresado datos')
                intentos += 1
            # Si el usuario y contraseña son correctos
            elif usser == usuario_valido and password == contrasenia_valida:
                print('Datos correctamente ingresados!')
                print(f"Bienvenido, {usser}")
            # Si los datos son incorrectos
            elif usser != usuario_valido or password != contrasenia_valida:
                print('¡Operacion invalida!')
                intentos += 1
                if intentos < 3:
                    print(f"Sesion fallida. Le quedan {3 - intentos} intentos")
                elif intentos == 3:
                    print('Se ha bloqueado la sesion. Espere unos minutos!')

    def depositar(self, deposito):
        try:
            lim_deposito = 500000
            if deposito < lim_deposito:
                if self.saldo == 0:
                    print(f"Su saldo es de ${self.saldo}")
                elif self.saldo > 0:
                    self.saldo += deposito   # Suma al saldo
                    print(f"Su saldo es de ${self.saldo}")
                else:
                    print('Error en la operacion')
            else:
                print('Ha excedido el limite de deposito permitido por dia! Intentelo en 24 hs!')
        except ValueError:
            print('Operacion invalida (debe ingresar un numero)')

    def retirar(self, monto):
        try:
            lim_retiro = 4000000
            if monto <=lim_retiro:
                if self.saldo == 0:
                    print(f"Su saldo es de ${self.saldo}")
                elif self.saldo > 0:
                    self.saldo -= monto_retiro   # Resta del saldo
                    print(f"Su saldo es de ${self.saldo}")
                else:
                    print('Error en la operacion')
            else:
                print('Ha excedido al limite de transferencias! Intentelo en 24 hs!')
        except ValueError:
            print('Operacion invalida (debe ingresar un numero)')

    def prestamos(self, prestamo):
        try:
            monto_prestamo = int(prestamo)
            if monto_prestamo <= 50000:
                if self.saldo == 0:
                    print(f"Su saldo es de ${self.saldo}")
                elif self.saldo > 0:
                    self.saldo += monto_prestamo
                    print(f"Su saldo es de ${self.saldo}")
                else:
                    print('Error en la operacion')
            else:
                print('Ha excedido al limite del prestamo! Vuelva a intentarlo en 24 hs!')
        except ValueError:
            print('Operacion invalida (debe ingresar un numero)')

# ============================================================
# Creo un objeto de la clase CuentaBancaria
# ============================================================
#Se crea el objeto
Cuenta_Banco = CuentaBancaria(20000000,'Juan Perez')
#Creo la ventana
ventana = tk.Tk()
ventana.title('Banco Galicia')
ventana.geometry('1080x890')

#Aca seria las variables que guarden las opciones
#monto    = float(usuario.get())
#deposito = float(usuario.get())
#retiro   = float(usuario.get())

#Creo la entrada
usuario = tk.Entry(ventana)
usuario.pack()
terminal_eleccion = usuario.get() #aca guardo la opcion que el usuario elige
#Botones
boton_retirar = tk.Button(ventana,text='Retirar dinero',command = Cuenta_Banco.retirar(usuario.get()))
boton_retirar.pack()
boton_depositar = tk.Button(ventana,text='Depositar dinero', command = Cuenta_Banco.depositar(usuario.get()))
boton_depositar.pack()
boton_prestamo = tk.Button(ventana,text = 'Pedir prestamo', commando = Cuenta_Banco.prestamos(usuario.get()))
boton_prestamo.pack()
ventana.mainloop()

# ============================================================
# PRUEBA RAPIDA EN CONSOLA (descomentar si se quiere probar)
# ============================================================
# Cuenta_Banco.loguear_usuario()
# Cuenta_Banco.depositar(10000)
# Cuenta_Banco.retirar(5000)
# Cuenta_Banco.prestamos(20000)
# print(f"Saldo final: ${Cuenta_Banco.saldo}")

# ============================================================
# PROYECTO 1B: VERSION TKINTER (INCOMPLETA, PERO LA DEJAMOS)
# ============================================================
# NOTA: Esta parte NO funciona bien porque mezcla input() con Tkinter.
# La dejo comentada para que veas como NO se debe hacer.
# ============================================================

# ventana = tk.Tk()
# ventana.title('Banco Galicia')
# ventana.geometry('1080x890')

# # Entry para que el usuario escriba el monto
# entrada_monto = tk.Entry(ventana)
# entrada_monto.pack()

# # Funcion que toma el texto del Entry y llama a los métodos
# def ejecutar_deposito():
#     try:
#         monto = float(entrada_monto.get())
#         Cuenta_Banco.depositar(monto)
#     except ValueError:
#         print("Error: ingresa un numero valido")

# # Botones (CADA UNO LLAMA A UNA FUNCION DIFERENTE)
# boton_depositar = tk.Button(ventana, text='Depositar dinero', command=ejecutar_deposito)
# boton_depositar.pack()

# # (Faltan los otros botones, pero la idea es la misma)

# ventana.mainloop()

# ============================================================
# PROYECTO 2: SEMAFORO CON TECLA ESPACIO (VENTANA3)
# ============================================================
# Esta versión cambia el color de fondo de la ventana
# cada vez que se presiona la barra espaciadora.
# ============================================================

# Variable global para llevar la cuenta de cuántas veces se presionó espacio
contador_espacio = 0

# Creo la ventana
ventana3 = tk.Tk()
ventana3.title('Aplicacion de cambiar color (tecla espacio)')
ventana3.geometry('600x400')
ventana3.config(bg='white')

# Etiqueta que muestra un mensaje
mensaje3 = tk.Label(ventana3, text="Presiona ESPACIO para cambiar de color")
mensaje3.pack()

# Funcion que se ejecuta al presionar una tecla
def tecla_presionada(event):
    global contador_espacio
    # Lista de colores para ir rotando
    colores = ['yellow', 'red', 'green']
    
    # Si la tecla presionada es la barra espaciadora
    if event.keysym == 'space':
        # Elegimos el color segun el contador 
        nuevo_color = colores[contador_espacio % len(colores)]
        ventana3.config(bg=nuevo_color)   # Cambia el fondo de la ventana
        contador_espacio += 1             # Aumentamos el contador para el próximo color
        # Actualizamos el mensaje para que el usuario sepa qué color se puso
        mensaje3.config(text=f"Color actual: {nuevo_color}")
    else:
        # Si presiona otra tecla, mostramos un mensaje
        mensaje3.config(text="Presiona solo ESPACIO para cambiar de color")

# Vinculamos el evento "presionar tecla" a la función
ventana3.bind("<Key>", tecla_presionada)

# ============================================================
# PROYECTO 3: SEMÁFORO CON BOTÓN (VENTANA2)
# ============================================================
# Esta version dibuja un circulo que cambia de color
# cada vez que se presiona el botón.
# ============================================================

def semaforo_cambiar_colores():

    # Lista de colores posibles
    semaforo_colores = ['rojo', 'amarillo', 'verde']
    eleccion_CPU = random.choice(semaforo_colores)
    
    # Segun el color elegido, cambiamos el fill del óvalo
    if eleccion_CPU == 'rojo':
        # itemconfig cambia propiedades de un elemento ya dibujado
        canvas.itemconfig(circulo_unico, fill='red')
    elif eleccion_CPU == 'amarillo':
        canvas.itemconfig(circulo_unico, fill='yellow')
    elif eleccion_CPU == 'verde':
        canvas.itemconfig(circulo_unico, fill='green')
    else:
        # Por si acaso (nunca debería pasar)
        canvas.itemconfig(circulo_unico, fill='black')

# Creo la ventana del semáforo
ventana2 = tk.Tk()
ventana2.title('Semaforo con boton')
ventana2.geometry('400x400')

# Creo un canvas (lienzo) donde dibujare el circulo
canvas = tk.Canvas(ventana2, height=300, width=300, bg='white')
canvas.pack(pady=20)

# Dibujo un circulo (ovalo) en el centro del canvas.
# Las coordenadas: (x1,y1) esquina superior izquierda del rectangulo que lo contiene,
# (x2,y2) esquina inferior derecha.
# El color inicial es gris (apagado).
circulo_unico = canvas.create_oval(50, 50, 250, 250, fill='gray', outline='black')

# Botón que al presionarlo ejecuta la función semaforo_cambiar_colores
boton_semaforo = tk.Button(ventana2, text='Cambiar color', command=semaforo_cambiar_colores)
boton_semaforo.pack(pady=10)

# ============================================================
# EJECUCION DE LAS VENTANAS
# ============================================================
# NOTA: Para que las dos ventanas se muestren, debemos llamar a mainloop()
# de CADA una. Pero como Tkinter solo permite una ventana principal,
# aquí usamos ventana2 y ventana3 como ventanas independientes.
# ============================================================

# Iniciamos el bucle de eventos de la ventana del semáforo con botón
ventana2.mainloop()

# La ventana3 también tiene su propio mainloop, pero si la ponemos
# después de ventana2.mainloop(), se ejecutará CUANDO SE CIERRE ventana2.
# Para que funcionen al mismo tiempo, no se puede con Tkinter básico.
# Por ahora, dejamos que se ejecute una después de la otra.
# Si quieres que ambas funcionen, deberías usar Toplevel o hilos.
# ============================================================

# NOTA: Si ejecutas este archivo, verás primero la ventana2 (semáforo con botón).
# Cuando la cierres, se abrirá la ventana3 (semáforo con tecla espacio).
# Si quieres que ambas estén abiertas al mismo tiempo, cambia la estructura
# usando Toplevel. Pero para mantenerlo simple, lo dejamos así.