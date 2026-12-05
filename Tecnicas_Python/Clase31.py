# =================================================================
# EJERCICIO DE SUPERMERCADO USANDO CONCATENACION DE FUNCIONES
# =================================================================
# Este programa simula un carrito de compras. El usuario elige productos,
# puede ver el total, aplicar un descuento fijo y salir con la opcion 0.
# =================================================================

total = 0      # Variable para guardar la suma de los precios de los productos
op = ''        # Variable para guardar la opcion que elige el usuario

# ------------------------------------------------------------
# FUNCION 1: importe
# ------------------------------------------------------------
# Propósito: Muestra el total actual y lo devuelve
def importe(total):
    print('El total que ha comprado es:', total)
    return total

# ------------------------------------------------------------
# FUNCION 2: coca_cola
# ------------------------------------------------------------
def coca_cola(valor):
    print('Compra una coca de', valor)
    return valor

# ------------------------------------------------------------
# FUNCION 3: pepsi
# ------------------------------------------------------------
def pepsi(valor):
    print('Compraste una pepsi de 1 litro y medio de', valor)
    return valor

# ------------------------------------------------------------
# FUNCION 4: oreos
# ------------------------------------------------------------
# NOTA: Esta funcion NO tiene return, por lo que devuelve None
# Pero igual suma el precio porque se hace aparte
def oreos(valor):
    print('Ha comprado un paquete de galletitas Oreo de:', valor)

    # ------------------------------------------------------------
    # FUNCION 5: leche
    # ------------------------------------------------------------
def leche(valor):
    print('Compra un sachet de leche', valor)
    return valor

# ------------------------------------------------------------
# FUNCION 6: carne
# ------------------------------------------------------------
def carne(valor):
    print('Compra un kilo de carne', valor)
    return valor

# ------------------------------------------------------------
# FUNCION 7: pan
# ------------------------------------------------------------
def pan(valor):
    print('Compra un kilo de pan', valor)
    return valor

# ------------------------------------------------------------
# FUNCION 8: calcular_descuento
# ------------------------------------------------------------
# Propósito: Devuelve el monto del descuento (fijo: 1000 pesos)
def calcular_descuento():
    descuento = 1000
    return descuento

# ------------------------------------------------------------
# FUNCION 9: aplicar_descuento
# ------------------------------------------------------------
# Propósito: Toma el total y el descuento, y devuelve el total final
def aplicar_descuento(total, descuento):
    total_final = total - descuento
    return total_final

# ------------------------------------------------------------
# BUCLE PRINCIPAL (MENU)
# ------------------------------------------------------------
while True:

    # Muestro las opciones del menu
    print('====================================')
    print('1. coca-cola (3500)')
    print('2. pepsi (4000)')
    print('3. oreos (3500)')
    print('4. leche (3000)')
    print('5. carne (15000)')
    print('6. pan (2000)')
    print('7. mostrar recibo')
    print('8. aplicar descuento (1000 fijo)')
    print('9. calcular total final')
    print('0. SALIR')
    print('====================================')

    # Pido al usuario que elija una opcion
    op = int(input('Elija una opcion: '))

    # --------------------------------------------------------
    # OPCION 1: coca-cola
    # --------------------------------------------------------
    if op == '1':
        coca_cola(3500)
        total = total + 3500
        print('Total parcial:', total)

        # --------------------------------------------------------
        # OPCION 2: pepsi
        # --------------------------------------------------------
    elif op == '2':
        pepsi(4000)
        total = total + 4000
        print('Total parcial:', total)

        # --------------------------------------------------------
        # OPCION 3: oreos
        # --------------------------------------------------------
    elif op == '3':
        oreos(3500)
        total = total + 3500
        print('Total parcial:', total)

        # --------------------------------------------------------
        # OPCION 4: leche
        # --------------------------------------------------------
    elif op == '4':
        leche(3000)
        total = total + 3000
        print('Total parcial:', total)

        # --------------------------------------------------------
        # OPCION 5: carne
        # --------------------------------------------------------
    elif op == '5':
        carne(15000)
        total = total + 15000
        print('Total parcial:', total)

        # --------------------------------------------------------
        # OPCION 6: pan
        # --------------------------------------------------------
    elif op == '6':
        pan(2000)
        total = total + 2000
        print('Total parcial:', total)

        # --------------------------------------------------------
        # OPCION 7: mostrar recibo (total actual sin descuento)
        # --------------------------------------------------------
    elif op == '7':
        importe(total)

        # --------------------------------------------------------
        # OPCION 8: aplicar descuento (se guarda el descuento en una variable)
        # --------------------------------------------------------
    elif op == '8':
        descuento_aplicado = calcular_descuento()
        print('Se aplico un descuento de', descuento_aplicado)

        # --------------------------------------------------------
        # OPCION 9: calcular total final con descuento (concatenacion)
        # --------------------------------------------------------
    elif op == '9':
        # Primero obtengo el descuento, luego aplico al total original
        # Asi se hace la concatenacion de funciones
        total_con_descuento = aplicar_descuento(total, calcular_descuento())
        print('El total final con descuento es:', total_con_descuento)

        # --------------------------------------------------------
        # OPCION 0: SALIR (break)
        # --------------------------------------------------------
    elif op == '0':
        print('Gracias por su compra. Hasta luego!')
        break

    # --------------------------------------------------------
    # OPCION INVALIDA
    # --------------------------------------------------------
    else:
        print('Opcion no valida. Intente de nuevo.')

        # Fin del programa