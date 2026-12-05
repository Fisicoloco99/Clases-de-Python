# ==================================================================================================
# FICHA BASE
# ==================================================================================================
class FichaBase:  # Ficha Molde
    # Es una plantilla que contiene los atributos y metodos comunes a todos los personajes (Mago, Caballero, etc.).
    # CONSTRUCTOR: se ejecuta cuando creamos una nueva ficha
    # Recibe todos los parametros necesarios para crear una unidad
    def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio):
        self.__clase = clase  # Nombre de la unidad (ej: "Guerrero", "Mago")
        self.__vida = vida  # Puntos de vida actuales de la unidad
        self.__ataque = ataque  # Poder de ataque base de la unidad
        self.__defensa = defensa  # Puntos de defensa (reducen el danio recibido)
        self.__punto_mov = punto_mov  # Cantidad de casillas que puede moverse por turno
        self.__rango = rango  # Distancia maxima a la que puede atacar
        self.__danio = danio  # danio propio, este va a ser para los ataques especiales,  no es lo mismo el ataque basico que el ataque especial

    def defenderse_recibir_danio(
        self, danio_recibido
    ):  # aca se tiene qu usar un parametro mas para que se pueda atacar y defender..no tiene sentido usar self.__danio aca como parametro
        """Aplica la defensa al danio recibido (el danio no puede ser negativo)."""
        self.__defensa = (
            self.__defensa - danio_recibido
        )  # aca es el danio que nos hace otro personaje, NO self.__danio
        if (
            self.__defensa < 0
        ):  # si la defensa se vuelve negativa, le resto a la vida y no tengo que hacer una funcion recibir danio. Basicamente seria como Mateo me sugirio y yo aca lo mejore
            danio_a_vida = (
                -self.__defensa
            )  # esto seria si la defensa es negativa, o sea, si el danio que recibio le gana , lo guardo aca como "variable"
            self.__vida = (
                self.__vida - danio_a_vida
            )  # aca seria la funcion de recibir danio reducida en esta cuenta!
            self.__defensa = 0  # aca la defensa es 0,
            # aca voy a hacer prueba y error, quiero que se regenere aunque sea 100 ptos de DEF, asi
            self.__defensa += 100
            if self.__vida < 0:
                self.__vida = 0
                return danio_a_vida
            else:
                return 0  # no hubo danio a la vida, en caso que el danio no haya superado a la defensa del personaje
        else:
            return self.__defensa

    def estar_vivo(self):  # con esto compruebo si esta vivo el personaje
        return self.__vida > 0  # si esta vivo, funciona.

    def mostrar_estadisticas(self):
        print(
            f"La clase del personaje es:{self.__clase},la vida del personaje es:{self.__vida},ATQ:{self.__ataque},DEF:{self.__defensa},RANGO:{self.__rango},PTOS DE MOVIMIENTOS:{self.__punto_mov}"
        )

    def mostrar_vida(self):
        print(
            f"La clase del personaje es:{self.__clase},la vida del personaje es:{self.__vida},ATQ:{self.__ataque},DEF:{self.__defensa}"
        )  # aca devuelvo lo que por ahora quiero mostrar , como la vida, magia, ataque, ataque especial


# ============================================================
#  MAGO
# ============================================================
class Mago(FichaBase):
    def __init__(
        self,
        clase,
        vida,
        ataque,
        defensa,
        punto_mov,
        rango,
        danio,
        vida_max,
        magia,
        ultimate,
    ):
        super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio)
        self.__magia = magia  # aca defino el nuevo atributo del mago, magia
        self.__vida_max = vida_max  # aca defino un tope de vida maxima para que no este roto el mago)
        self.__ultimate = ultimate

    def ataque_basico(self, objetivo):
        costo_de_magia = 250  # puse una pequeña cantidad que resta al ataque normal,esto es de ejemplo
        if self.__magia >= costo_de_magia:  # si la magia del personaje es mayor al costo magia
            self.__magia = self.__magia - costo_de_magia # que se actualice la magia, asi no es infinita y esta roto el mago
            print(f"Hechizo de Fuego: Infernus! Los puntos de ataque son: {self.__ataque}, le queda {self.__magia}")  # se imprime el mensaje del ataque "comun"
            danio_final = objetivo.defenderse_recibir_danio(self.__ataque)  # el danio final lo guardo en una variable, asi se puede reusar, aca estaria diciendo que el mago ataca usando su ataque, o sea, self.__ataque
            return danio_final  # aca devuelve el ataque al objetivo, o sea, cualquier ficha
        else:
            self.__magia = (250 + self.__magia)  # aca sumo magia, en caso que no tiene magia
            print("No posees suficiente magia")
            print("Se te recargara la magia, pero...ESO NO evita que te ataquen, jugador")
            # Algun personaje ataca al Mago
            danio_final = self.__defenderse_recibir_danio(objetivo.ataque)  # aca uso la funcion atacar del objeto FICHABASE, OJO aca es solo el ataque basico, no el ataque especial. Falta uno para ataque especial
            print(f"Vida del {self.__clase} :{self.__vida}HP y la magia del {self.__clase} es de:{self.__magia}")  # mensaje mostrando la vida,magia y
            return danio_final

    def ataque_especial(self, objetivo):  # aca uno ataca al objetivo
        costo_de_magia = 300  # costo de magia para ataque especial
        if self.__magia >= costo_de_magia:  # si la magia del mismo mago es superior o igual al costo
            self.__magia = self.__magia - costo_de_magia  # aca se actualiza la magia del mismo Mago
            print(f"Hechizo especial prohibido: Doom! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia},player")
            danio_ataque_final = objetivo.defenderse_recibir_danio(self.__danio)# aca atacaria a cualquier ficha
            return danio_ataque_final  # aca devuelve el danio que recibio el oponente
        else:
            self.__magia += 250  # aca se actualiza la magia del mago
            print("No posees suficiente magia")
            print("Se te recargara la magia, pero...ESO NO evita que te ataquen, jugador")
            # Algun personaje ataca al Mago
            danio_final = self.__defenderse_recibir_danio(objetivo.ataque)
            print(f"Vida del {self.__clase} player , le quedan :{self.__vida} HP,jugador")
            return danio_final

    def curacion_magica(self, objetivo):
        self.__vida_max = 400
        curacion = 30
        costo_de_magia = 100
        if self.__vida < self.__vida_max and self.__magia >= costo_de_magia:
            self.__magia = self.__magia - costo_de_magia
            self.__vida = min(self.__vida + curacion, self.__vida_max)
            print(f"El {self.__clase} ha restaurado {curacion} HP, vida actual {self.__vida} HP")
            return self.__vida
        else:
            self.__magia = self.__magia + 250
            print(f"El {self.__clase} NO ha podido restaurar sus HP y fue atacado")
            danio_final = self.__defenderse_recibir_danio(objetivo.ataque)
            print(f"El {self.__clase} le quedan {self.__vida} HP")
            return danio_final

    def ataque_finale(self, objetivo):
        self.__ultimate = 100000000000000000000000000000000000000000000000000000
        costo_magia = 1000
        if self.__magia > costo_magia:
            print(f"El{self.__clase} usa su hechizo de magia final. DARK MAGIG ATTACK FINAAAL! inflige:{self.__ultimate}")
            danio_ultimate = self.__defenderse_recibir_danio(objetivo.ataque)
            return danio_ultimate
        else:
            self.__magia += 250  # aca se actualiza la magia del mago
            print("No posees suficiente magia")
            print("Se te recargara la magia, pero...ESO NO evita que te ataquen, jugador")
            # Algun personaje ataca al Mago
            danio_final = self.__defenderse_recibir_danio(objetivo.ataque)
            print(f"Vida del {self.__clase} player , le quedan :{self.__vida} HP,jugador")
            return danio_final


# ============================================================
# CABALLERO
# ============================================================
class Caballero(FichaBase):
    def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio):
        super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio)

    def ataque_basico(self, objetivo):
        print(f"Estocada Mortal! Los puntos de ataque son: {self.__ataque}")
        danio_final = objetivo.defenderse_recibir_danio(self.__ataque)
        return danio_final

    def ataque_especial(self, objetivo):
        print(f"Maza de la muerte! danio inflingido es: {self.__danio}")
        danio_final = objetivo.defenderse_recibir_danio(self.__danio)
        return danio_final


# IA DEL MAGO


class IA_Base_Mago:
    def __init__(self)  # no necesito atributos para las IAs, por ahora esta es una IA para una sola clase, pero se podria unir todas las IA en un modeulo
        def evalua_situacion_magia(self, objeto):  # aca objeto es el mago, enemigo es el personaje que quiero atacar
            if objeto.magia >= 1000:
                objeto.ataque_finale() #te mata de una si puede
            else:
                objeto.ataque_especial()

        def evalua_situacion_vida(self, objeto,enemigo):
            if objeto.vida<180 and objeto.vida>160:
                objeto.curacion_magica()  # no hace falta jugador
            else:
                self.__evalua_situacion_magia(objeto, enemigo)
                objeto.ataque_especial()

            if objeto.vida<=150 and objeto.vida>=130:
                objeto.curacion_magica
            else:
                objeto.ataque_basico()

        def ataque_segun_magia(self,objeto,enemigo):
            if objeto.magia>=800 and objeto.magia<=900:
                objeto.ataque_especial()
            else: 
                objeto.ataque_basico()

            if objeto.magia<=700 and objeto.magia>=600:
                objeto.ataque_especial()
            else:
                objeto.ataque_basico()
                
            if objeto.magia<=500 and objeto.magia>=400:
                objeto.defenderse_recibir_danio()
            else:
                objeto.ataque_basico()



