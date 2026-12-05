# ----------- CODIGO CON ERRORES --------------


class Producto:

    def _init_(self, nombre, precio):
        nombre = nombre
        self.precio = precio
        stock = 0

    def mostrar():
        print(self.nombre)
        print(self.precio)
        print(self.stock)


class Carrito:

    def _init_(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos = producto

    def eliminar_producto(self, nombre):

        for producto in self.producto:

            if producto.nombre == nombre:
                self.productos.remove(nombre)

    def calcular_total(self):

        total = 0

        for producto in productos:
            total = producto.precio

        return precio

    def mostrar_productos(self):

        print("=== PRODUCTOS ===")

        for producto in self.productos:
            producto.mostrar


class Cliente:

    def _init_(self, nombre):

        nombre = nombre
        carrito = Carrito()

    def comprar(self):

        print("Cliente:", self.nombre)

        carrito.mostrar_productos()

        print("TOTAL")

        print(carrito.calcular_total)


class Tienda:

    def _init_(self):

        self.clientes = []
        self.productos = []

    def agregar_producto(self, producto):

        self.producto.append(producto)

    def agregar_cliente(self, cliente):

        clientes.append(cliente)

    def mostrar_productos(self):

        for producto in self.productos:
            producto.mostrar()

    def buscar_producto(self, nombre):

        for producto in self.productos:

            if producto.nombre == nombre:
                return nombre

        return False


tienda = Tienda()

p1 = Producto("Monitor", 35000)
p2 = Producto("Mouse", 12000)
p3 = Producto("Teclado", 18000)

tienda.agregar_producto(p1)
tienda.agregar_producto(p2)
tienda.agregar_producto(p3)

cliente = Cliente("Juan")

tienda.agregar_cliente(cliente)

cliente.carrito.agregar_producto(p1)
cliente.carrito.agregar_producto(p2)
cliente.carrito.agregar_producto(p3)

cliente.carrito.eliminar_producto("Mouse")

cliente.comprar()

print("Productos disponibles")

tienda.mostrar_productos()

print("Buscar")

print(tienda.buscar_producto("Monitor").precio)


# ---------- CLASE TIENDA ----------
class Tienda:
    def __init__(self):
        # Lista donde se guardarán los clientes de la tienda.
        self.clientes = []
        # Lista donde se guardarán los productos disponibles.
        self.productos = []

    def agregar_producto(self, producto):
        # Agrega un producto a la lista de productos de la tienda.
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        # Agrega un cliente a la lista de clientes de la tienda.
        self.clientes.append(cliente)

    def mostrar_productos(self):
        # Recorre la lista de productos y llama a su metodo mostrar() para que cada uno se muestre.
        for producto in self.productos:
            producto.mostrar()

    def buscar_producto(self, nombre):
        # Busca un producto por nombre en la lista de productos.
        for producto in self.productos:
            if producto.nombre == nombre:
                return nombre  # Retorna el nombre si lo encuentra.
        return False  # Si no lo encuentra, devuelve False.


# ---------- CLASE PRODUCTO ----------
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def mostrar(self):
        # Muestra el nombre y el precio del producto.
        print(self.nombre)
        print(self.precio)


# ---------- CLASE CARRITO ----------
class Carrito:
    def __init__(self):
        # Lista donde se guardan los productos que el cliente agrega.
        self.productos = []

    def agregar_producto(self, producto):
        # Agrega un producto al carrito.
        self.productos.append(producto)

    def eliminar_producto(self, nombre):
        # Busca un producto por nombre y lo elimina del carrito.
        for producto in self.productos:
            if producto.nombre == nombre:
                self.productos.remove(producto)  # Lo elimina.
            else:
                print(
                    "No hay nada en el carrito!"
                )  # Este mensaje se imprimira muchas veces, cuidado.

    def calcular_total(self):
        # Suma los precios de todos los productos del carrito.
        total = 0
        for producto in self.productos:
            total += producto.precio
        return total

    def mostrar_productos(self):
        # Muestra todos los productos del carrito.
        print("=== PRODUCTOS ===")
        for producto in self.productos:
            print(producto.nombre, producto.precio)


# ---------- CLASE CLIENTE ----------
class Cliente:
    def __init__(self, nombre, carrito):
        self.nombre = nombre
        self.carrito = carrito  # El carrito se asigna al cliente.

    def comprar(self):
        # Muestra el nombre del cliente y los productos de su carrito.
        print("Cliente:", self.nombre)
        self.carrito.mostrar_productos()
        print("TOTAL")
        print(self.carrito.calcular_total())


# ---------- CREACION DE OBJETOS ----------
tienda = Tienda()  # Instancia de la tienda.

# Se crean tres productos.
p1 = Producto("Monitor", 35000)
p2 = Producto("Mouse", 12000)
p3 = Producto("Teclado", 18000)

# Se agregan los productos a la tienda.
tienda.agregar_producto(p1)
tienda.agregar_producto(p2)
tienda.agregar_producto(p3)

# Se crea un carrito vacío.
carrito = Carrito()

# Se crea un cliente y se le asigna el carrito.
cliente = Cliente("Juan", carrito)

# Se agrega el cliente a la tienda.
tienda.agregar_cliente(cliente)

# El cliente agrega productos a su carrito.
cliente.carrito.agregar_producto(p1)
cliente.carrito.agregar_producto(p2)
cliente.carrito.agregar_producto(p3)

# El cliente "compra" (muestra su carrito y el total).
cliente.comprar()

# Elimina un producto del carrito (por nombre, pero el parametro sobra).
cliente.carrito.eliminar_producto(p1, "Mouse")


# ---------- MENÚ PRINCIPAL ----------
while True:
    print("=" * 20)
    print("WALLAMART")
    print("=" * 20)
    print("1:MOSTRAR PRODUCTOS")
    print("2:BUSCAR EN LA TIENDA")
    print("3:AGREGAR AL CARRITO")
    print("4:MOSTRAR TOTAL")
    print("5:PAGAR")
    print("6:SALIR")
    op = int(input("Escriba su opcion: "))

    if op == 1:
        print("Escogiste la opcion 1: MOSTRAR PRODUCTOS")
        print("Productos disponibles")
        tienda.mostrar_productos()

    elif op == 2:
        print("Escogiste la opcion 2: BUSCAR EN LA TIENDA")
        print("...Buscando...")
        # Busca el producto llamado 'Monitor'
        print("Objeto encontrado")
        print(tienda.buscar_producto(p1, "Monitor"))

    elif op == 3:
        print("Escogiste la opcion 3: AGREGAR AL CARRITO")
        print("¿Que producto desea agregar?")
        print("1.Monitor")
        print("2.Mouse")
        print("3.Teclado")
        suboption = int(input("Escoja su opcion, numerica: "))
        if suboption == 1:
            print("Se agrego exitosamente")
            carrito.agregar_producto(p1)
        elif suboption == 2:
            print("Se agrego exitosamente")
            carrito.agregar_producto(p2)
        elif suboption == 3:
            print("Se agrego exitosamente")
            carrito.agregar_producto(p3)
        else:
            print("Error! No selecciono nada!")

    elif op == 4:
        print("Escogiste la opcion 4: MOSTRAR TOTAL")
        # Llama a calcular_total()
        print(cliente.carrito.calcular_total())

    elif op == 5:
        print("Escogiste la opcion 5: PAGAR")
        # Aquí falta la lógica de pago (vaciar carrito, mensaje, etc.)

    elif op == 6:
        print("Escogiste la opcion 6: SALIR")
        break
