# =================================================================
# QUE ES UN OBJETO? (explicación)
# =================================================================
# Un objeto es como una CAJA que tiene:
#   - ATRIBUTOS: datos (vida, ataque, nombre)
#   - METODOS: funciones que puede hacer (atacar, recibir danio)
#
# class es la palabra CLAVE para crear un molde
# __init__ es el CONSTRUCTOR (se ejecuta al crear el objeto)
# self es el objeto mismo
# =================================================================


# -----------------------------------------------------------------
# CLASE PERSONAJE (ejemplo basico)
# -----------------------------------------------------------------
class personaje:
    def __init__(self, nombre, vida):
        self.__nombre = nombre
        self.__vida = vida

    def saludar(self):
        print(f"Hola, soy {self.__nombre}")

        # Prueba (esto esta fuera de la clase, por eso se ejecuta)
        prota_ejemplo = personaje("Dante", 100)
        print("--- EJEMPLO DE PERSONAJE ---")
        print(prota_ejemplo.nombre, prota_ejemplo.vida)
        prota_ejemplo.saludar()
        print()

        # -----------------------------------------------------------------
        # CLASE AUTO (otro ejemplo)
        # -----------------------------------------------------------------


class auto:
    def __init__(self, marca, velocidad):
        self.__marca = marca
        self.__velocidad = velocidad

    def mostrar_info(self):
        print(f"Auto: {self.__marca}, velocidad: {self.__velocidad} km/h")

        mi_auto = auto("Ferrari", 320)
        print("--- EJEMPLO DE AUTO ---")
        mi_auto.mostrar()
        print()

        # -----------------------------------------------------------------
        # CLASE ENEMIGO
        # -----------------------------------------------------------------


class enemigo:
    def __init__(self, nombre, vida):
        self.__nombre = nombre
        self.__vida = vida

    def recibir_danio(self, danio):
        self.__vida -= danio
        print(
            f"  {self.__nombre} recibió {danio} de danio. Vida restante: {self.__vida}"
        )

        antagonista = enemigo("Vergil", 100)
        print("--- EJEMPLO DE ENEMIGO ---")
        print(f"Vida inicial de {antagonista.nombre}: {antagonista.vida}")
        antagonista.recibir_danio(20)
        print()

        # =================================================================
        # CLASES PARA EL COMBATE
        # =================================================================


class protagonista:
    def __init__(self, nombre, vida, ataque):
        self.__nombre = nombre
        self.__vida = vida
        self.__ataque_base = ataque

    def infligir_danio(self):
        return self.__ataque_base

    def recibir_danio(self, danio):
        self.__vida -= danio

    def saludar(self):
        print(f"Hola, soy {self.__nombre}")


class villano:
    def __init__(self, nombre, vida, ataque):
        self.__nombre = nombre
        self.__vida = vida
        self.__ataque_base = ataque

    def infligir_danio(self):
        return self.__ataque_base

    def recibir_danio(self, danio):
        self.__vida -= danio
        print(f"  {self.__nombre} ahora tiene {self.__vida} HP")

    def saludar(self):
        print(f"Hola, soy {self.__nombre}")

        # =================================================================
        # PROGRAMA PRINCIPAL - LA PELEA (ACa EMPIEZA TODO)
        # =================================================================

        # 1. Creo los personajes
        dante = protagonista("Dante", 200, 40)  # 200 vida, ataque 40
        vergil = villano("Vergil", 200, 45)  # 200 vida, ataque 45

        # 2. Muestro el inicio
        print("\n=== COMIENZA LA BATALLA FINAL ===")
        dante.saludar()
        vergil.saludar()
        print(f"{dante.nombre} - Vida: {dante.vida} | Ataque: {dante.ataque_base}")
        print(f"{vergil.nombre} - Vida: {vergil.vida} | Ataque: {vergil.ataque_base}")
        print()

        # 3. Combate por turnos
        turno = 1
        while dante.vida > 0 and vergil.vida > 0:
            print(f"--- TURNO {turno} ---")

            # Dante ataca
            danio_dante = dante.infligir_danio()
            print(f"{dante.nombre} ataca con Rebellion! danio: {danio_dante}")
            vergil.recibir_danio(danio_dante)

            if vergil.vida <= 0:
                print(f"\n{vergil.nombre} ha caído! {dante.nombre} GANA!")
                break

            # Vergil ataca
            danio_vergil = vergil.infligir_danio()
            print(f"{vergil.nombre} ataca con Yamato! danio: {danio_vergil}")
            dante.recibir_danio(danio_vergil)

            if dante.vida <= 0:
                print(f"\n{dante.nombre} ha caído! {vergil.nombre} GANA!")
                break

            # Muestro la vida despues del floatercambio
            print(f"  {dante.nombre} vida: {dante.vida} HP")
            print(f"  {vergil.nombre} vida: {vergil.vida} HP")
            print()
            turno += 1

            print("\n=== FIN DEL COMBATE ===")
