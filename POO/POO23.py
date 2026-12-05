# ====================================================================================
# SEMAFORO CON CLASE (Version simple)
# ====================================================================================
import tkinter as tk  # Importo la libreria para hacer interfaces graficas

class Semaforo:  # Creo una clase llamada Semaforo
    def __init__(self):  # Constructor de la clase (se ejecuta al crear un objeto)
        self.estado = "rojo"  # El estado inicial del semaforo es "rojo"

    def cambiar(self):  # Metodo para cambiar el estado del semaforo
        if self.estado == "rojo":  # Si el estado actual es rojo
            self.estado = "amarillo"  # Paso a amarillo
        elif self.estado == "amarillo":  # Si el estado actual es amarillo
            self.estado = "verde"  # Paso a verde
        else:  # Si no es rojo ni amarillo (o sea, es verde)
            self.estado = "rojo"  # Vuelvo a rojo

semaforo = Semaforo()  # Creo un objeto de la clase Semaforo

ventana = tk.Tk()  # Creo la ventana principal
ventana.title("Semaforo")  # Le pongo titulo a la ventana
ventana.geometry("400x650")  # Le doy tamaño (ancho x alto)

canvas = tk.Canvas(ventana, width=200, height=450)  # Creo un lienzo para dibujar
canvas.pack()  # Coloco el lienzo en la ventana

# Creo los tres ovalos (todos arrancan grises/apagados)
rojo = canvas.create_oval(50, 20, 150, 120, fill="gray")  # Ovalo de arriba (rojo)
amarillo = canvas.create_oval(50, 160, 150, 260, fill="gray")  # Ovalo del medio (amarillo)
verde = canvas.create_oval(50, 300, 150, 400, fill="gray")  # Ovalo de abajo (verde)

def actualizar():  # Funcion que actualiza los colores del semaforo
    # 1. Apago TODOS los ovalos (los pongo grises)
    canvas.itemconfig(rojo, fill="gray")  # Pongo el ovalo rojo en gris
    canvas.itemconfig(amarillo, fill="gray")  # Pongo el ovalo amarillo en gris
    canvas.itemconfig(verde, fill="gray")  # Pongo el ovalo verde en gris

    # 2. Enciendo SOLO el que corresponde al estado actual
    if semaforo.estado == "rojo":  # Si el estado es rojo
        canvas.itemconfig(rojo, fill="red")  # Enciendo el ovalo rojo
    elif semaforo.estado == "amarillo":  # Si el estado es amarillo
        canvas.itemconfig(amarillo, fill="yellow")  # Enciendo el ovalo amarillo
    elif semaforo.estado == "verde":  # Si el estado es verde
        canvas.itemconfig(verde, fill="green")  # Enciendo el ovalo verde

def cambiar_estado():  # Funcion que cambia el estado y actualiza
    semaforo.cambiar()  # Llamo al metodo cambiar() del semaforo
    actualizar()  # Actualizo los colores
    ventana.after(2000, cambiar_estado)  # Vuelvo a llamar a esta funcion en 2 segundos

tk.Button(ventana, text="Cambiar", command=cambiar_estado).pack(pady=10)  # Boton que llama a cambiar_estado()

actualizar()  # Muestro el estado inicial (rojo encendido)
ventana.mainloop()  # Bucle principal que mantiene la ventana abierta


# ====================================================================================
# CALCULADORA CIENTIFICA (con botones que funcionan)
# ===================================================================================
import tkinter as tk  # Importo tkinter para la interfaz
import math  # Importo math para funciones matematicas (sqrt, sin, cos, etc.)
import cmath  # Importo cmath para numeros complejos (sqrt de negativos, phase)

memoria = 0  # Variable global para la memoria de la calculadora

# ============================================================
# FUNCIONES BASICAS
# ============================================================
def sumar():  # Funcion para sumar los dos numeros de num1 y num2
    try:
        numero1 = float(num1.get())  # Obtengo el primer numero
        numero2 = float(num2.get())  # Obtengo el segundo numero
        resultado.config(text=f"Resultado:{numero1 + numero2}")  # Muestro la suma
    except ValueError:  # Si el usuario escribio letras
        resultado.config(text='Escriba un numero!')  # Muestro error

def restar():  # Funcion para restar
    try:
        numero1 = float(num1.get())
        numero2 = float(num2.get())
        resultado.config(text=f"Resultado:{numero1 - numero2}")
    except ValueError:
        resultado.config(text='Escriba un numero!')

def multiplicar():  # Funcion para multiplicar
    try:
        numero1 = float(num1.get())
        numero2 = float(num2.get())
        resultado.config(text=f"Resultado:{numero1 * numero2}")
    except ValueError:
        resultado.config(text='Escriba un numero!')

def dividir():  # Funcion para dividir
    try:
        numero1 = float(num1.get())
        numero2 = float(num2.get())
        if numero2 != 0:  # Si el segundo numero NO es cero
            resultado.config(text=f"Resultado:{numero1 / numero2}")
        else:  # Si es cero
            resultado.config(text='No se puede dividir por cero!')
    except ValueError:
        resultado.config(text='Escriba un numero!')

def potencia():  # Funcion para calcular potencia
    try:
        numero1 = float(num1.get())
        numero2 = float(num2.get())
        resultado.config(text=f"Resultado:{numero1 ** numero2}")  # numero1 elevado a numero2
    except ValueError:
        resultado.config(text='Escriba un numero!')

def raiz_cuadrada():  # Funcion para raiz cuadrada
    try:
        numero1 = float(num1.get())
        if numero1 > 0:  # Si es positivo
            resultado.config(text=f"Resultado:{math.sqrt(numero1)}")
        else:  # Si es negativo o cero
            resultado.config(text='Error! Escriba un numero POSITIVO!')
    except ValueError:
        resultado.config(text="Error en obtener la raiz cuadrada")

def seno():  # Funcion para seno (en grados)
    try:
        numero1 = float(num1.get())
        resultado.config(text=f"Resultado:{math.sin(math.radians(numero1))}")  # Convierto grados a radianes
    except ValueError:
        resultado.config(text="Error en la escritura")

def coseno():  # Funcion para coseno (en grados)
    try:
        numero1 = float(num1.get())
        resultado.config(text=f"Resultado:{math.cos(math.radians(numero1))}")
    except ValueError:
        resultado.config(text="Error en la escritura")

def tangente():  # Funcion para tangente (en grados)
    try:
        numero1 = float(num1.get())
        resultado.config(text=f"Resultado:{math.tan(math.radians(numero1))}")
    except ValueError:
        resultado.config(text="Error en la escritura")

def exponencial():  # Funcion para e elevado a x
    try:
        numero1 = float(num1.get())
        resultado.config(text=f"Resultado:{math.exp(numero1)}")
    except ValueError:
        resultado.config(text="Escriba un numero valido!")

def fraccion():  # Funcion para fraccion (igual que dividir)
    try:
        numero1 = float(num1.get())
        numero2 = float(num2.get())
        if numero2 != 0:
            resultado.config(text=f"Resultado:{numero1 / numero2}")
        else:
            resultado.config(text='No se puede encontrar la fraccion!')
    except ValueError:
        resultado.config(text='Escriba un numero!')

def pi():  # Funcion que muestra el numero pi
    resultado.config(text=f"Resultado:{math.pi}")

def valor_absoluto():  # Funcion para valor absoluto
    try:
        numero1 = float(num1.get())
        resultado.config(text=f"Resultado:{abs(numero1)}")
    except ValueError:
        resultado.config(text="Escriba un numero valido!")

def logaritmo():  # Funcion para logaritmo base 10
    try:
        numero1 = float(num1.get())
        resultado.config(text=f"Resultado:{math.log10(numero1)}")
    except ValueError:
        resultado.config(text="Escriba un numero positivo!")

def factorial():  # Funcion para factorial
    try:
        numero1 = int(num1.get())  # Convierto a entero (factorial solo acepta enteros)
        resultado.config(text=f"Resultado:{math.factorial(numero1)}")
    except ValueError:
        resultado.config(text="Escriba un numero entero positivo!")

def grados_a_radianes():  # Funcion para convertir grados a radianes
    try:
        numero1 = float(num1.get())
        resultado.config(text=f"Resultado:{math.radians(numero1)} rad")
    except ValueError:
        resultado.config(text="Escriba un numero valido!")

def radianes_a_grados():  # Funcion para convertir radianes a grados
    try:
        numero1 = float(num1.get())
        resultado.config(text=f"Resultado:{math.degrees(numero1)}°")
    except ValueError:
        resultado.config(text="Escriba un numero valido!")

# ============================================================
# FUNCIONES DE COMPLEJOS
# ============================================================
def complejo_sumar():  # Suma de numeros complejos
    try:
        z1 = complex(num1.get())  # Convierto el texto de num1 a complejo (ej: "3+4j")
        z2 = complex(num2.get())  # Convierto el texto de num2 a complejo
        resultado.config(text=f"Resultado:{z1 + z2}")
    except ValueError:
        resultado.config(text="Escriba numeros complejos validos! Ej: 3+4j")

def complejo_restar():  # Resta de complejos
    try:
        z1 = complex(num1.get())
        z2 = complex(num2.get())
        resultado.config(text=f"Resultado:{z1 - z2}")
    except ValueError:
        resultado.config(text="Escriba numeros complejos validos! Ej: 3+4j")

def complejo_multiplicar():  # Multiplicacion de complejos
    try:
        z1 = complex(num1.get())
        z2 = complex(num2.get())
        resultado.config(text=f"Resultado:{z1 * z2}")
    except ValueError:
        resultado.config(text="Escriba numeros complejos validos! Ej: 3+4j")

def complejo_dividir():  # Division de complejos
    try:
        z1 = complex(num1.get())
        z2 = complex(num2.get())
        if z2 != 0:  # Si el divisor no es cero
            resultado.config(text=f"Resultado:{z1 / z2}")
        else:
            resultado.config(text="No se puede dividir por cero!")
    except ValueError:
        resultado.config(text="Escriba numeros complejos validos! Ej: 3+4j")

def complejo_modulo():  # Modulo de un complejo (distancia al origen)
    try:
        z1 = complex(num1.get())
        resultado.config(text=f"Resultado:{abs(z1)}")
    except ValueError:
        resultado.config(text="Escriba un numero complejo valido! Ej: 3+4j")

def complejo_argumento():  # Argumento de un complejo (angulo)
    try:
        z1 = complex(num1.get())
        resultado.config(text=f"Resultado:{cmath.phase(z1)} rad")  # cmath.phase devuelve el angulo
    except ValueError:
        resultado.config(text="Escriba un numero complejo valido! Ej: 3+4j")

def complejo_conjugado():  # Conjugado de un complejo (cambia signo de la parte imaginaria)
    try:
        z1 = complex(num1.get())
        resultado.config(text=f"Resultado:{z1.conjugate()}")
    except ValueError:
        resultado.config(text="Escriba un numero complejo valido! Ej: 3+4j")

def complejo_parte_real():  # Parte real del complejo
    try:
        z1 = complex(num1.get())
        resultado.config(text=f"Resultado:{z1.real}")
    except ValueError:
        resultado.config(text="Escriba un numero complejo valido! Ej: 3+4j")

def complejo_parte_imaginaria():  # Parte imaginaria del complejo
    try:
        z1 = complex(num1.get())
        resultado.config(text=f"Resultado:{z1.imag}")
    except ValueError:
        resultado.config(text="Escriba un numero complejo valido! Ej: 3+4j")

# ============================================================
# FUNCIONES DE MEMORIA
# ============================================================
def guardar_memoria():  # Guarda el valor de num1 en memoria
    global memoria  # Necesito global para modificar la variable de afuera
    try:
        valor = float(num1.get())
        memoria = valor
        resultado.config(text=f"Guardado en la memoria: {memoria}")
    except ValueError:
        resultado.config(text="Escriba un numero para guardar en memoria!")

def recuperar_memoria():  # Muestra el valor guardado en memoria
    global memoria
    resultado.config(text=f"Memoria recuperada: {memoria}")

def sumar_a_memoria():  # Suma el valor de num1 a la memoria
    global memoria
    try:
        valor = float(num1.get())
        memoria += valor  # memoria = memoria + valor
        resultado.config(text=f"Memoria actualizada: {memoria}")
    except ValueError:
        resultado.config(text="Escriba un numero para sumar a memoria!")

def restar_a_memoria():  # Resta el valor de num1 a la memoria
    global memoria
    try:
        valor = float(num1.get())
        memoria -= valor  # memoria = memoria - valor
        resultado.config(text=f"Memoria actualizada: {memoria}")
    except ValueError:
        resultado.config(text="Escriba un numero para restar a memoria!")

def limpiar_memoria():  # Reinicia la memoria a 0
    global memoria
    memoria = 0
    resultado.config(text="Memoria reiniciada.")

# ============================================================
# FUNCIONES DE LA VENTANA1 (CUADRATICA)
# ============================================================
def cuadratica():  # Resuelve ecuaciones cuadraticas ax^2 + bx + c = 0
    try:
        a = float(terminoa.get())  # Coeficiente a
        b = float(terminob.get())  # Coeficiente b
        c = float(terminoc.get())  # Coeficiente c
        
        if a == 0:  # Si a es 0, no es cuadratica
            resultado1.config(text="Error: 'a' no puede ser 0")
            return  # Salgo de la funcion
        
        discriminante = b**2 - 4*a*c  # Calculo el discriminante
        
        # Usamos cmath.sqrt() que acepta negativos y devuelve complejos
        raiz = cmath.sqrt(discriminante)  # Raiz del discriminante (puede ser compleja)
        x1 = (-b + raiz) / (2*a)  # Primera solucion
        x2 = (-b - raiz) / (2*a)  # Segunda solucion
        
        # Si la parte imaginaria es 0, mostramos solo la parte real
        if abs(x1.imag) < 1e-12:  # Si la parte imaginaria es casi cero
            resultado1.config(text=f"Solucion 1: {x1.real:.4f} | Solucion 2: {x2.real:.4f}")
        else:  # Si hay parte imaginaria
            resultado1.config(text=f"Solucion 1: {x1:.4f} | Solucion 2: {x2:.4f}")
    
    except ValueError:
        resultado1.config(text="Error: ingresa numeros validos")

def raiz_potencia_general():  # Calcula raiz/potencia enesima
    try:
        numero1 = float(terminoa.get())  # Base
        numero2 = float(terminob.get())  # Numerador del exponente
        numero3 = float(terminoc.get())  # Denominador del exponente
        if numero3 != 0:  # Si el denominador no es cero
            resultado1.config(text=f"{numero1 ** (numero2 / numero3)}")  # base ^ (num/den)
        else:
            resultado1.config(text='No se ingreso correctamente')
    except ValueError:
        resultado1.config(text="Escriba numeros validos!")

# ============================================================
# NUEVAS FUNCIONES PARA LOS BOTONES NUMERICOS
# ============================================================

def insertar_en_num1(texto):  # Inserta el texto del boton en num1
    actual = num1.get()  # Obtengo lo que ya hay escrito
    num1.delete(0, tk.END)  # Borro todo
    num1.insert(0, actual + texto)  # Escribo lo anterior + lo nuevo

def limpiar_num1():  # Borra todo lo que hay en num1
    num1.delete(0, tk.END)  # Borro el Entry
    resultado.config(text="Resultado:")  # Reseteo el label de resultado

def calcular():  # Evalua la expresion escrita en num1
    try:
        expresion = num1.get()  # Obtengo la expresion (ej: "7+3*2")
        # eval() toma un string y lo ejecuta como si fuera codigo Python
        # CUIDADO: eval() es peligroso si el usuario escribe codigo malicioso.
        # Para una calculadora casera, esta bien. Pero en produccion, no lo uses.
        resultado_calculado = eval(expresion)  # Calculo el resultado
        resultado.config(text=f"Resultado:{resultado_calculado}")
    except ZeroDivisionError:  # Si hay division por cero
        resultado.config(text="Error: no se puede dividir por cero")
    except Exception:  # Cualquier otro error
        resultado.config(text="Error: expresion invalida")

# ============================================================
# VENTANA PRINCIPAL
# ============================================================
ventana = tk.Tk()  # Creo la ventana principal
ventana.title("Calculadora cientifica")  # Titulo de la ventana
ventana.geometry("900x900")  # Tamaño de la ventana

# Entry para los numeros
num1 = tk.Entry(ventana, width=20, font=("Arial", 14))  # Primer campo de entrada
num1.grid(row=0, column=0, columnspan=4, padx=5, pady=5)  # Lo coloco en la fila 0

num2 = tk.Entry(ventana, width=20, font=("Arial", 14))  # Segundo campo de entrada
num2.grid(row=1, column=0, columnspan=4, padx=5, pady=5)  # Lo coloco en la fila 1

# Label de resultado
resultado = tk.Label(ventana, text="Resultado:", font=("Arial", 14))  # Label para mostrar resultados
resultado.grid(row=2, column=0, columnspan=4, padx=5, pady=10)  # Lo coloco en la fila 2

# ============================================================
# GRILLA DE BOTONES NUMERICOS Y OPERADORES BASICOS
# ============================================================
# Los botones ahora SI funcionan: insertan su texto en num1.
# El boton '=' llama a la funcion calcular().
# ============================================================
botones = ['7','8','9','/','4','5','6','*','1','2','3','-','+','0','.','=']  # Lista de botones
fila = 3  # Empiezo en la fila 3
columna = 0  # Empiezo en la columna 0
for boton in botones:  # Recorro cada boton de la lista
    if boton == '=':  # Si el boton es '='
        # El boton '=' llama a calcular()
        tk.Button(ventana, text=boton, width=5, height=2,
                  command=calcular).grid(row=fila, column=columna, padx=2, pady=2)  # Lo creo con command=calcular
    else:  # Si es cualquier otro boton
        # Los demas botones insertan su texto en num1
        # Usamos lambda con b=boton para que cada boton recuerde su texto
        tk.Button(ventana, text=boton, width=5, height=2,
                  command=lambda b=boton: insertar_en_num1(b)).grid(row=fila, column=columna, padx=2, pady=2)  # Lo creo con lambda
    columna += 1  # Paso a la siguiente columna
    if columna > 3:  # Si llegue a la columna 4
        columna = 0  # Vuelvo a la columna 0
        fila += 1  # Bajo a la siguiente fila

# ============================================================
# BOTON "C" PARA LIMPIAR
# ============================================================
tk.Button(ventana, text="C (limpiar)", width=10, height=2,
          bg="red", fg="white", command=limpiar_num1).grid(row=fila, column=0, columnspan=2, padx=2, pady=2)  # Boton rojo que limpia

# ============================================================
# BOTONES CIENTIFICOS
# ============================================================
fila_cientificos = fila + 1  # Empiezo en la fila siguiente a la ultima usada

botones_cientificos = [("Sumar", sumar),("Restar", restar),("Multiplicar", multiplicar),("Dividir", dividir),("Potencia", potencia),("Raiz Cuadrada", raiz_cuadrada),("Seno", seno),("Coseno", coseno),("Tangente", tangente),("Exponencial", exponencial),("Fraccion", fraccion),("Numero pi", pi),("Valor absoluto", valor_absoluto),("Logaritmo", logaritmo),("Factorial", factorial),("Grados a radianes", grados_a_radianes),("Radianes a grados", radianes_a_grados),]

col = 0  # Columna inicial
f = fila_cientificos  # Fila inicial
for texto, funcion in botones_cientificos:  # Recorro cada tupla
    tk.Button(ventana, text=texto, width=15, command=funcion).grid(row=f, column=col, padx=2, pady=2)  # Creo el boton
    col += 1  # Siguiente columna
    if col > 1:  # Si llegue a la columna 2 (2 columnas para los cientificos)
        col = 0  # Vuelvo a 0
        f += 1  # Bajo de fila

# ============================================================
# BOTONES DE COMPLEJOS
# ============================================================
fila_complejos = f + 1  # Fila siguiente

botones_complejos = [("Complejo: sumar", complejo_sumar),("Complejo: restar", complejo_restar),("Complejo: multiplicar", complejo_multiplicar),("Complejo: modulo", complejo_modulo),("Complejo: argumento", complejo_argumento),]
col = 0
f = fila_complejos
for texto, funcion in botones_complejos:
    tk.Button(ventana, text=texto, width=20, command=funcion).grid(row=f, column=col, padx=2, pady=2)
    col += 1
    if col > 1:
        col = 0
        f += 1

# ============================================================
# BOTONES DE MEMORIA
# ============================================================
fila_memoria = f + 1  # Fila siguiente

botones_memoria = [ ("Guardar memoria", guardar_memoria),("Recuperar memoria", recuperar_memoria),("Sumar a memoria", sumar_a_memoria),("Restar a memoria", restar_a_memoria),("Limpiar memoria", limpiar_memoria),]

col = 0
f = fila_memoria
for texto, funcion in botones_memoria:
    tk.Button(ventana, text=texto, width=20, command=funcion).grid(row=f, column=col, padx=2, pady=2)
    col += 1
    if col > 1:
        col = 0
        f += 1

# ============================================================
# VENTANA1 (CUADRATICA)
# ============================================================
ventana1 = tk.Tk()  # Creo la segunda ventana
ventana1.title("Cuadratica")  # Titulo
ventana1.geometry("600x400")  # Tamaño

terminoa = tk.Entry(ventana1, width=15, font=("Arial", 12))  # Entry para a
terminoa.grid(row=0, column=0, padx=5, pady=5)

terminob = tk.Entry(ventana1, width=15, font=("Arial", 12))  # Entry para b
terminob.grid(row=1, column=0, padx=5, pady=5)

terminoc = tk.Entry(ventana1, width=15, font=("Arial", 12))  # Entry para c
terminoc.grid(row=2, column=0, padx=5, pady=5)

tk.Button(ventana1, text="Resolver Cuadratica", command=cuadratica, width=20).grid(row=3, column=0, padx=5, pady=5)  # Boton cuadratica
tk.Button(ventana1, text="Raiz/Potencia enesima", command=raiz_potencia_general, width=20).grid(row=4, column=0, padx=5, pady=5)  # Boton raiz/potencia

resultado1 = tk.Label(ventana1, text="Resultado", font=("Arial", 12))  # Label de resultado de la cuadratica
resultado1.grid(row=5, column=0, padx=5, pady=10)

# ============================================================
# INICIAR LAS VENTANAS
# ============================================================
ventana1.mainloop()  # Bucle de la ventana1 (cuadratica)
ventana.mainloop()  # Bucle de la ventana principal (calculadora)