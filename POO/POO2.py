# POO---> tiene 4 pilares: herencia, poliformismo, abstraccion y encapsulamiento
#
# ABSTRACCION: trata de mantener el codigo lo mas limpio posible, los class , los objetos y funciones se impotarn ,
# se ocultan los detalles que no son necesarios. Mas que nada que quede limpio y legible
#
# ENCAPSULAMIENTO: proteger los datos, a veces las variables son privadas o publicas, mas que nada va por el lado de como se protegen los datos
# No es una encriptacion, mas que nada va por si es publico o privado. Si es publico de todos lados y si fuera privado no se podria usar del todo
#
# HERENCIA: En POO, esto es algo que mas vamos a usar porque la idea seria que imaginemos
# con la clase personaje y tenemos que hacer dinosaurio, caballeros, magos y demas
# y tenemos un personaje base, los dinosaurios tiene habilidades de gruñido, puedo modificar el personaje base y que tenga un hijo
# casi como copiar y pega.La herencia es tomar una clase ya hecha, modificarla y modificar los metodos, parametros y funciones.
#
# POLIFORMISMO: Yo puedo tener un objeto gato y perro, si les pongo para que floateractuen una funcion hablar ambos(metodo),
# uno ladra y otro maulla, tiene mismo metodo pero no hacen lo mismo
# Agarrar dos objetos que pueden tener mismo metodos pero hacen cosas distfloatas
#
# Herencia        1ºimportante
# Poliformismo    2ºimportante
# Encapsulamineto 3ºimportante
# Abstraccion     4ºimportante
#
class personaje:
    def __init__(self, nombre, vida, defensa):
        self.__nombre = nombre
        self.__vida = vida
        self.__defensa = defensa

    def mostrar_info(self):
        print(self.__nombre)

    def atacar(self):
        print("Ataque basico")
        # esto se vuelve poliformismo forzoso, el padre (persona) y dinosaurio(hijo) poseen la misma funcion pero no el mismo print


class dinosaurio(
    personaje
):  # dinosaurio es hijo de personaje,basicamente hereda todo de personaje , personaje es 'padre'
    def atacar(self):
        print(
            "Mordedura"
        )  # estaria sobreescribiendo en el hijo, el padre mantiene lo mismo. Solo cambio el print pero puedo cambiar todo!
        # Mas que nada la herencia le doy nombre , vida, defensa, ataque, lo basico


class joaquines(personaje):
    pass  # son clones sin funciones de personaje


# cuando queremos hacer un cambio a sus parametrs se hace con un nuevo contructor, si quisiera cambiarle la vida , por ejemplo que dinosaurios
# sea de 200 y de personaje de 100


class dinosaurio(personaje):
    def __init__(self, nombre, vida, defensa):
        super().__init__(vida)
        self.__vida = vida

        # va aparte el argentinosaurio
        argentinosaurio = dinosaurio(
            "Argentinosaurio", 3000, 2000
        )  # objeto tipo dinosaurio.
        # si quisiera impromir alguna caracteristica de los objetos como la vida.
        print(argentinosaurio.nombre)
        print(argentinosaurio.vida)
        print(argentinosaurio.defensa)

        # si quiero hacer un cambio


class dinosaurio(personaje):
    def __init__(self, nombre, vida, defensa, mana):  # solo le cambie el constructor
        super().__init__(self, nombre, vida, defensa)
        self.__mana = mana  #

    def atacar(self):
        print("Mordedura")
        # Que pasa si le agrego un nuevo metodo? Veamos


class dinosaurio(personaje):
    def __init__(
        self, nombre, vida, defensa, mana
    ):  # solo le cambie el constructor  de 'hijo'
        super().__init__(
            self, nombre, vida, defensa
        )  # es el constructor original (el de padre) para agregar mana
        self.__mana = mana

    def gruñir(self):
        print("RAWWWWW")

    def atacar(self):
        print("Mordedura")
        # No se puede eliminar los metodos del padre, no se va a registrar. El hijo no se muestra o no funciona bien.
        # Por eso es importante que no se elimine los metodos del padre.Se pueden eliminar los parametros pero no los metodos.
        # Supongomas que los joaquines no tiene nombre


class joaquines(personaje):
    def __init__(self, vida, defensa):
        super().__init__(
            nombre, vida, defensa
        )  # super te trae el constructor original, si se ejecuta ,
        # en la terminal va a tirar error porque en la clase de joaquines recibe 4 parametros
        # (este de aca, nombre,vida,defensa y mana) y le estoy metiendo 3 parametros 'padre'


# ==================================================================================================================================================#
# ejercicio: hacer un personaje , un objeto padre y tres hijos, hablar, caminar,bailar padre pero que sus hijos tengo metodos modificados
# nombre, vida, edad y ID
class personaje:
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad

    def mostrar_info(self):
        print(self.__nombre, self.__edad)


class hijos1(personaje):
    def __init__(self, nombre, vida, edad):
        super().__init__(self, nombre)
        self.__vida = vida
        self.__edad = edad

    def bailar(self):
        print("Wiii!")

        Padre = personaje("Juan", 20)

        Hijo1 = hijos1("Jose", 20, 30)

        Hijo1.bailar()
        # class hijos2(personaje):
        #    def __init__(self,nombre,vida,edad,ID,beber):
        #        super().__init__(self,nombre,vida,edad,ID)
        #       self.__beber = beber
        #    def caminar(self):
        #        print('Puedo caminar!')

        # class hijos3(personaje):
        #    def __init__(self,nombre,vida,edad,ID,morir):
        #       super().__init__(self,nombre,vida,edad,ID)
        #       self.__morir = morir
        #    def saludar(self):
        #        print('Hola')

        # Hija2 = hijos2('Ana', 30,15,86401986401,200)
        # Hijo3 = hijos3('Edgar',10,10,1462984169,'zzzz')
