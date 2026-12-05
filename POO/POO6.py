default jugador_x = 0
default jugador_y = 0

default destino_x = 0
default destino_y = 0

init python:

    class ficha_base:
        """Clase base para todas las unidades del juego."""

        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y):
            self.__clase = clase  # Nombre de la unidad
            self.__vida = vida  # Vida actual
            self.__max_vida = vida  # Vida maxima
            self.__ataque = ataque  # Puntos de ataque base
            self.__defensa = defensa  # Puntos de defensa
            self.__punto_mov = punto_mov  # Movimiento por turno
            self.__rango = rango  # Alcance de ataque
            self.__danio = danio  # danio base (para ataques especiales)

            # Coordenadas en el tablero
            self.__x = x
            self.__y = y
            self.__ = True

        def mover(self, x, y):
            self.__x = x
            self.__y = y

        def defenderse(self, danio_recibido):
            """Aplica la defensa al danio recibido (el danio no puede ser negativo)."""
            danio_final = danio_recibido - self.__defensa
            if danio_final < 0:
                danio_final = 0
            return danio_final

        def recibir(self, danio):
            """Resta vida al recibir danio. Si la vida llega a 0, la unidad muere."""
            self.__vida = self.__vida - danio
            if self.__vida < 0:
                self.__vida = 0

    # ============================================================
    #  MAGO
    # ============================================================
    class Mago(ficha_base):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, magia, x, y):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y)
            self.__magia = magia
            self.__nombre = clase

        def ataque_basico(self, objetivo=None):
            print(f"Hechizo de Fuego: Infernus! Los puntos de ataque son: {self.__ataque}")
            if objetivo:
                danio_final = objetivo.defenderse(self.__ataque)
                objetivo.recibir(danio_final)
                return danio_final
            return self.__ataque

        def ataque_especial(self, objetivo=None):
            print(f"Hechizo especial prohibido: Doom! danio inflingido es: {self.__danio}")
            if objetivo:
                danio_final = objetivo.defenderse(self.__danio)
                objetivo.recibir(danio_final)
                return danio_final
            return self.__danio

    # ============================================================
    # CABALLERO
    # ============================================================
    class Caballero(ficha_base):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y)
            self.__nombre = clase

        def ataque_basico(self, objetivo=None):
            print(f"Estocada Mortal! Los puntos de ataque son: {self.__ataque}")
            if objetivo:
                danio_final = objetivo.defenderse(self.__ataque)
                objetivo.recibir(danio_final)
                return danio_final
            return self.__ataque

        def ataque_especial(self, objetivo=None):
            print(f"Maza de la muerte! danio inflingido es: {self.__danio}")
            if objetivo:
                danio_final = objetivo.defenderse(self.__danio)
                objetivo.recibir(danio_final)
                return danio_final
            return self.__danio


default Merlin = Mago("Mago", 200, 25, 30, 5, 5, 30, 100, 0, 0) # Añadidas x,y coordenadas

default Lancelot = Caballero("Caballero", 150, 45, 20, 3, 3, 45, 1, 1) #Añadidas x,y coordenadas


label start:

    scene black

    menu:

        'atacar':
            $danio_Merlin = Merlin.ataque_basico(Lancelot)
            $renpy.say(None,f"Merlin ataca! " f"danio efectivo: {danio_Merlin}")
            $ renpy.say(None, f"Lancelot vida restante: {Lancelot.vida}")
        'ataque especial':

            $danio_especial_Merlin = Merlin.ataque_especial(Lancelot)

            $renpy.say(None,f"Merlin usa su ataque especial! " f"danio efectivo: {danio_especial_Merlin}")

            $ renpy.say(None, "Merlin decide defenderse.")
        'defenderse':
            $ Merlin.defenderse()
            $ renpy.say(None,"Merlin se defiende!")

    #store es donde almacena ren py , o sea, donde guarda las coordenas en este caso



