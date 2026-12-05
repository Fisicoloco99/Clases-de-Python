# La base de datos se basan en el conceptde crud. Un crud es inciales,


#######################################################################################################################################################################################################

# ESTO LO QUE PROPUSO EL PROFE Y LO HIZO EN CLASE!

class Libro:
    def __init__(self,titulo,codigo,autor, año):
        self.titulo = titulo
        self.codigo = codigo
        self.autor = autor
        self.año = año
    def mostrar_libro(self):
        print(f" Su libro es {self.titulo}, su codigo {self.codigo}, el autor {self.autor} y el año de publicacion es {self.año}")

biblioteca =[]

#Crear libro
def crear_libro():
    codigo = int(input('Ingrese de forma numerica el codigo'))
    titulo = input('Ingrese el titulo del libro')
    autor = input('Ingrese el titulo del libro')
    año = int(input('Ingrese el titulo del libro'))
    libro = Libro(codigo,titulo,autor,año)
    biblioteca.append(libro)
    print('Se agrego el libro')

def mostrar_libro():
    if not biblioteca:
        print('No hay libros')
        return
    print('Hay libros')
    for libro in biblioteca: #recursividad
        libro.mostrar()

def modificar_libro():
    codigo = int(input('Ingrese de forma numerica el codigo'))
    for libro in biblioteca:
        if libro.codigo == codigo:
            libro.titulo = input('Escriba el titulo del libro')
            libro.autor  = input('Escriba el autor del libro')
            libro.año    = int(input('Escriba el año de pubicacion del libro'))
            nuevo_libro = Libro(codigo,libro.titulo,libro.autor,libro.año)
            biblioteca.append(nuevo_libro)


def eliminar():
    codigo = int(input('Escriba su codigo del libro'))
    for libro in biblioteca:
        if libro.codigo == codigo:
            biblioteca.remove(libro)
            print('Libro eliminado')
        else:
            print('No eliminaste el libro!')