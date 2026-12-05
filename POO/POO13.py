# ============================================================
# REPASO DE VACACIONES - PROGRAMACION ORIENTADA A OBJETOS
# ============================================================
import math #type: ignore

class FichaBase:
    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def mostrar(self):
        print(self.a, self.b, self.c, self.d)
# ============================================================
# CLASE Calculadora
# ============================================================
class Calculadora:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    # Metodo suma: devuelve la suma de los tres números.
    def suma(self):
        return self.a + self.b + self.c

    # Metodo restar: devuelve la resta del primero menos los otros dos.
    def restar(self):
        return self.a - self.b - self.c

    # Metodo division: divide a entre b (si b no es cero).
    def division(self):
        if self.b != 0:
            return self.a / self.b
        else: 
            print('Error!')

    # Metodo multiplicacion: multiplica los tres números.
    def multiplicacion(self):
        return self.a * self.b * self.c

    # Metodo cuadratica: resuelve la ecuación ax² + bx + c = 0.
    def cuadratica(self):
        discriminante = math.sqrt((self.b)**2 - 4 * self.a * self.c)
        if discriminante >= 0:
            x1 = (-self.b + discriminante) / (2 * self.a)
            x2 = (-self.b - discriminante)/ (2 * self.a)
            print(f"Las soluciones son: {x1} y {x2}")
        else: 
            print('ERROR!')
# ============================================================
# PRUEBA DE LA CALCULADORA
# ============================================================
calculo_matematicos = Calculadora(1, 2, 1)

# Imprimo los resultados de cada operacion
print(calculo_matematicos.suma())           
print(calculo_matematicos.restar())       
print(calculo_matematicos.multiplicacion()) 
print(calculo_matematicos.division())       
print(calculo_matematicos.cuadratica())    

# ============================================================
# CLASE Producto1
# ============================================================

class Producto1:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
# ============================================================
# CLASE Carrito1
# ============================================================

class Carrito1:
    # Constructor: inicializa una lista vacia de productos.
    def __init__(self):
        self.productos = []

    # Metodo agregar: recibe un producto y lo agrega a la lista.
    def agregar(self, producto):
        self.productos.append(producto)
        print("Se agrego exitosamente el producto!")

    # Metodo calcular_total: recibe un total (parametro) y suma los precios.
    def calcular_total(self, total):
        for i in self.productos:
            total += i.precio
        return total
# ============================================================
# PRUEBA DEL CARRITO
# ============================================================

# Creo un carrito vacio
carro = Carrito1()

# Creo tres productos
pan   = Producto1("Pan", 2000)
agua  = Producto1("Agua", 3000)
hielo = Producto1("Hielo", 60000)

# Inicializo el total en 0 (esto debería hacerlo el método calcular_total)
total = 0

# Agrego los productos al carrito
carro.agregar(pan)   # Se agrega el pan
carro.agregar(agua)  # Se agrega el agua
carro.agregar(hielo) # Se agrega el hielo

# Calculo el total y lo imprimo
valor = carro.calcular_total(total)  
print(valor)  # 2000 + 3000 + 60000 = 65000