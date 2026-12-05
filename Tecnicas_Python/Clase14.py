# =================================================================
# CLASE 21-4-2026- FUNCIONES, LISTAS, DICCIONARIOS, CARRITO DE COMPRAS
# =================================================================
# DETECCION DE ERRORES
#EJEMPLO 1
def calcular_total(precio, cantidad)
    total = precio * cantidad
    return total

def aplicar_descuento(total):
    if total > 1000
        descuento = total * 0.1
    else:
        descuento = 0
    return total - descuento

def mostrar_resultado(total_final)
    print("El total a pagar es: " + total_final)

precio = input("Ingrese el precio del producto: ")
cantidad = input("Ingrese la cantidad: ")

total = calcular_total(precio, cantidad)
total_con_descuento = aplicar_descuento(total)

mostrar_resultado(total_con_descuento)
#EJEMPLO 2
def agregar_producto(nombre, precio, cantidad, carrito):
    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    carrito.append(producto)

def calcular_subtotal(producto):
    return producto["precio"] * producto["cantidad"]

def calcular_total(carrito):
    total = 0
    for producto in carrito
        total = total + calcular_subtotal(producto)
    return total

def aplicar_descuento(total):
    if total > 2000:
        return total * 0.85
    elif total > 1000:
        return total * 0.90
    else
        return total

def mostrar_resumen(carrito, total_final):
    print("----- RESUMEN -----")
    for producto in carrito:
        print(producto["nombre"] + ": $" + producto["precio"] + " x " + producto["cantidad"])
    print("TOTAL FINAL: $" + total_final)

carrito = []

while True:
    nombre = input("Nombre del producto: ")
    precio = input("Precio: ")
    cantidad = input("Cantidad: ")

    agregar_producto(nombre, precio, cantidad, carrito)

    continuar = input("¿Agregar otro producto? (s/n): ")
    if continuar == "n":
        break

total = calcular_total(carrito)
total_final = aplicar_descuento(total)

mostrar_resumen(carrito, total_final)
# ----------------------------------------------------------------
# PARTE 1: CÓDIGO CORREGIDO (PRIMERA VERSIÓN - COMPRA SIMPLE)
# ----------------------------------------------------------------

# Definimos una función que calcula el total (precio * cantidad)
# Las funciones ayudan a reutilizar código y a organizarlo mejor
def calcular_total(precio, cantidad):
    total = precio * cantidad  # Multiplicamos precio por cantidad
    return total               # Devolvemos el resultado con return

# Función que aplica un descuento del 10% si el total es mayor a 1000
def aplicar_descuento(total):
    if total > 1000:               # Si el total supera los 1000
        descuento = total * 0.1    # Calculamos el 10% de descuento
    else:
        descuento = 0              # Si no, no hay descuento
    return total - descuento       # Devolvemos el total con el descuento aplicado

# Función que muestra el resultado final (convierte el número a string para poder concatenarlo)
def mostrar_resultado(total_final):
    # str(total_final) convierte el número en texto para poder unirlo con el otro texto
    print("El total a pagar es: " + str(total_final))

# Pedimos al usuario que ingrese el precio y la cantidad
# Usamos int() para convertir el texto que devuelve input() en un número entero
precio = int(input("Ingrese el precio del producto: "))
cantidad = int(input("Ingrese la cantidad: "))

# Llamamos a las funciones en orden: primero calculamos total, luego aplicamos descuento
total = calcular_total(precio, cantidad)               # Calculamos el total sin descuento
total_con_descuento = aplicar_descuento(total)         # Le aplicamos el descuento si corresponde

# Mostramos el resultado final llamando a la función mostrar_resultado
mostrar_resultado(total_con_descuento)


# =================================================================
# PARTE 2: CARRITO DE COMPRAS CON DICCIONARIOS (VERSIÓN CORREGIDA)
# =================================================================

# ¿Qué es un diccionario?
# Un diccionario es una estructura que guarda información en pares "clave: valor".
# Ejemplo: {"nombre": "pan", "precio": 70, "cantidad": 2}
# A diferencia de las listas, los diccionarios no tienen orden, pero podemos acceder a los valores usando las claves.

# Función que agrega un producto al carrito
# Recibe: nombre (string), precio (float), cantidad (int) y la lista carrito (list)
def agregar_producto(nombre, precio, cantidad, carrito):
    # Creamos un diccionario para guardar toda la información del producto
    producto = {
        "nombre": nombre,      # Clave "nombre" con su valor
        "precio": precio,      # Clave "precio" con su valor
        "cantidad": cantidad   # Clave "cantidad" con su valor
    }
    # Añadimos este diccionario a la lista del carrito
    carrito.append(producto)

# Función que calcula el subtotal de un producto (precio * cantidad)
def calcular_subtotal(producto):
    # Accedemos al valor del diccionario usando la clave entre corchetes y comillas
    return producto["precio"] * producto["cantidad"]

# Función que calcula el total del carrito sumando el subtotal de cada producto
def calcular_total(carrito):
    total = 0
    # Recorremos cada diccionario (cada producto) que está dentro de la lista carrito
    for producto in carrito:
        # Vamos sumando los subtotales al total
        total = total + calcular_subtotal(producto)
    return total

# Función que aplica descuento según el total de la compra
def aplicar_descuento(total):
    if total > 2000:            # Si supera los 2000, descuento del 15%
        return total * 0.85
    elif total > 1000:          # Si supera los 1000 pero no los 2000, descuento del 10%
        return total * 0.90
    else:                       # Si no supera los 1000, no hay descuento
        return total

# Función que muestra el resumen del carrito
def mostrar_resumen(carrito, total_final):
    print("----- RESUMEN -----")
    # Recorremos cada producto del carrito
    for producto in carrito:
        # subtotal = calcular_subtotal(producto)   # Podemos calcular el subtotal, aunque no lo usemos en el print
        # Mostramos nombre, precio y cantidad
        # str() convierte los números en texto para poder concatenarlos con el resto del texto
        print(producto["nombre"] + ": $" + str(producto["precio"]) + " x " + str(producto["cantidad"]))
    # Mostramos el total final, también convertido a string
    print("TOTAL FINAL: $" + str(total_final))

# Creamos una lista vacía que será nuestro carrito
carrito = []

# Bucle infinito (while True) que se rompe cuando el usuario dice "n"
while True:
    # Pedimos los datos del producto
    nombre = input("Nombre del producto: ")
    # Convertimos a float para poder tener precios con decimales (ej: 99.90)
    precio = float(input("Precio: "))
    # Convertimos a entero porque la cantidad siempre es un número entero
    cantidad = int(input("Cantidad: "))

    # Agregamos el producto al carrito llamando a la función
    agregar_producto(nombre, precio, cantidad, carrito)

    # Preguntamos si quiere seguir agregando productos
    continuar = input("¿Agregar otro producto? (s/n): ")
    if continuar == "n":   # Si el usuario ingresa "n", salimos del bucle
        break

# Calculamos el total del carrito sin descuento
total = calcular_total(carrito)

# Aplicamos el descuento correspondiente
total_final = aplicar_descuento(total)

# Mostramos el resumen final de la compra
mostrar_resumen(carrito, total_final)


# =================================================================
# PARTE 3: EJEMPLO DE DICCIONARIOS (BOLSA DE LA COMPRA)
# =================================================================

# Creamos una lista vacía llamada "bolsa" para guardar varios diccionarios
bolsa = []

# Creamos un diccionario que representa un producto (pan)
producto = {
    'nombre': 'pan',
    'precio': 70,
    'cantidad': 2
}

# Creamos otro producto (ajo)
producto1 = {
    'nombre': 'ajo',
    'precio': 701,
    'cantidad': 2
}

# Creamos otro producto (donas)
producto2 = {
    'nombre': 'donas',
    'precio': 704,
    'cantidad': 2
}

# Agregamos los productos a la lista "bolsa"
bolsa.append(producto)   # Posición 0
bolsa.append(producto1)  # Posición 1
bolsa.append(producto2)  # Posición 2

# Accedemos al nombre del producto que está en la posición 1 de la lista (ajo)
# Primero accedemos a la posición [1] de la lista, que es un diccionario,
# y luego a la clave 'nombre' de ese diccionario
print(bolsa[1]['nombre'])   # Esto imprimirá "ajo"


# =================================================================
# PARTE 4: EJEMPLO DE LOGUEO (REGISTRO E INGRESO DE USUARIO)
# =================================================================

# NOTA IMPORTANTE: Esta parte del código está INCOMPLETA y tiene errores.
# Te la dejo comentada para que entiendas la idea, pero no está terminada.

# Inicializamos variables vacías para usuario y contraseña
usuario = ''
contrasena = ''

# Mostramos el menú de opciones
print('------------------- Elija una opción --------------------')
print('1. Registrarse')
print('2. Ingresar')
op = input('Ingrese su opción seleccionada: ')

# Si el usuario elige registrarse
if op == '1':
    usuario2 = input('Ingrese su usuario: ')
    contrasena2 = input('Ingrese su contraseña: ')
    print('Registro exitoso')
    # Aquí faltaría guardar usuario2 y contrasena2 en algún lugar (ej: un diccionario o variable global)
    # También falta definir la función comprabacion_de_registros

# Si el usuario elige ingresar (loguearse)
elif op == '2':
    usuario2 = input('Ingrese su usuario: ')
    contrasena2 = input('Ingrese su contraseña: ')
    # Comprobamos que las variables originales no estén vacías (pero esto está mal, porque usuario y contrasena están vacías)
    if len(usuario) > 0 and len(contrasena) > 0:
        # Aquí debería comprobar si usuario2 y contrasena2 coinciden con lo registrado
        # Falta definir la función comprabacion_de_comprobacion
        print("Usuario y contraseña correctos")
    else:
        print('Usuario o contraseña inválidos')
else:
    print("Opción no válida")
