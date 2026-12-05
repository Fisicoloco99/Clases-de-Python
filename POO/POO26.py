# Supermercado
#boton añadir, eliminar, carrito,borrar carrito, elimiar especifico, calcular compra
import tkinter as tk
ventana = tk.Tk()
ventana.title('Supermercado DIA')
ventana.geometry('600x400')
#variable global
total = 0
#creo la etiqueta
etiqueta = tk.Label(ventana,text="")
etiqueta.grid()
#creo la entrada
entrada = tk.Entry(ventana) #aca estaria la entrada que quiero usar con int
entrada.grid()
#creo el objeto producto y carrito
class Producto:
    def __init__ (self,nombre,precio):
        self.nombre = nombre
        self.precio = precio
    def __str__(self):
        return f"{self.nombre} - ${self.precio}"
class Carrito:
    def __init__(self):
        self.lista_vacia_compras = []
    def agregar_producto(self, producto):
        self.lista_vacia_compras.append(producto)
    def quitar_productos(self, producto):
        if producto in self.lista_vacia_compras:
            self.lista_vacia_compras.remove(producto)
    def calcular_total(self):
        total = 0
        for producto in self.lista_vacia_compras:
            total += producto.precio
        etiqueta.config(text=f"Total de la compra: ${total}")
    def mostrar_lista(self):
        if len(self.lista_vacia_compras) == 0:
            etiqueta.config(text="El carrito esta vacio")
            return
        texto = "Carrito actual:\n"
        for producto in self.lista_vacia_compras:
            texto += f"- {producto}\n"   # aca se usa __str__ de Producto
        etiqueta.config(text=texto)
    def vaciar_carrito(self):
        self.lista_vacia_compras = []
        etiqueta.config(text="Carrito vaciado")
def menu(): # aca deberia ir labels
    etiqueta.config(text ="1. Ver Productos disponibles./2. Agregar Producto al carrito./3. Quitar Producto del carrito/4. Ver carrito/5. Salir")

#aca se crear los objetos
lista_de_productos = [Producto('Nesquik',2000),Producto('Pepsi',3500),Producto('Quilmes',5500),Producto('Coca-cola',5000),Producto('Cafe Bonafide',9000)]
carro_de_compras = Carrito()
#aca tengo el problema que debo ponerlo todo en una funcion porque sino no se ejecuta como quiero, se ejecuta una sola vez.
def ejecutar_opciones():
    texto = entrada.get()
    if texto == "":
        etiqueta.config(text='Escriba alguna opcion que ofrece el menú')
        return
    try:
        eleccion_usuario = int(texto)
    except ValueError:
        etiqueta.config(text='Escriba un numero valido')
        return
    # Limpio el entry despues de leer
    entrada.delete(0, tk.END)
    if eleccion_usuario == 1:
        etiqueta.config(text="Seleccionaste 1:VER ProductoS DISPONIBLES")
        for i in range(len(lista_de_productos)):
            productos = lista_de_productos[i]
            etiqueta.config(text=f"  {i+1}. {productos.nombre} - ${productos.precio}")
    else:
        tk.Label(text = 'Escoja una operacion correcta!').grid()

pan   = Producto('Pan',2000)
agua  = Producto('Agua',3000)
hielo = Producto('Hielo',60000)
carro_de_compras.agregar_producto(pan)
carro_de_compras.agregar_producto(agua)
carro_de_compras.agregar_producto(hielo)
#valor = carro_de_compras.calcular_total(total)
#tk.Label(valor)
#BOTONES
boton_1 = tk.Button(ventana,text = "Escoja su operacion",command = menu)
boton_1.grid()
boton_2 = tk.Button(ventana, text="Ejecutar", command=ejecutar_opciones)
boton_2.grid()


ventana.mainloop()
#1. que muestre el menu , deberia usar un label menu() o algo parecido
#2. aca deberia ir un entry o algo opcion = int(input("Escriba su opcion en numero!"))
#3 opciones cuando se selecciona el entry
#4. que se valide o vea que ande
#5. crear los botones