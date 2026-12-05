# 30-6-2026 DEPURACION DE CODIGO
class FichaBase:

    def _init_(self, clase, vida, ataque, defensa,
               punto_mov, rango, danio, x, y): # aca estan los atributos
        # ERROR: el metodo init debe tener dos guiones bajos __init__
        self.__clase = clase
        self.__vida = vida
        self.__ataqe = ataque # aca esta mal escrito, es self.__ataque
        self.__defenza = defensa # aca esta mal escrito, es self.__defensa
        self.__punto_mov = punto_mov
        self.__rango = rango
        self.__danio = danio
        self.__x == x # aca esta mal el =, esta demas (deberia ser self.__x = x)
        self.__y = y
        self.__ = "True"  # podria ser booleano True sin comillas

    def mover(x, y): # aca falta el self (deberia ser def mover(self, x, y):)
        self.__x = x
        self.__y == y # esta mal porque tiene un = demas (deberia ser self.__y = y)

    def recibir(self, danio):
        self.__vida =- danio  # esto es un operador de asignacion incorrecto (deberia ser self.__vida -= danio)

    def esta_vivo(self):
        return self.__vidas > 0 # aca esta mal escrito vidas, es vida

    def mostrar_info(self):
        print(clase) # aca si quiero imprimir el clase, deberia ser self.__clase
        print(self.__vida)

class Mago(FichaBase):

    def __init__(self, clase, vida, ataque, defensa,
                 punto_mov, rango, danio, magia, x, y):

        super()._init__(
            clase, vida, ataque, defensa,
            punto_mov, rango, danio, x
        ) # no va a funcionar porque le falta el atributo y (y ademas el metodo init esta mal escrito)

        self.__magia = magia

    def ataque_basico(self) #le falta dos puntos :
        print("Bola de fuego")

    def ataque_especial(self):
        print(self.__danioo) # esta mal escrito, danioo tiene una o demas, asi que deberia ser danio

    def potenciador(self):
        return self.__magia / "10" # esta mal, dividi la magia del mago (deberia ser /10)

    def recuperar_magia(self):
        self.__magia + 15 # le falta un return o print de recuperar magia y ademas encima que no se actualiza la magia , deberia ser self.__magia = self.__magia + 15

class Guerrero(FichaBase):

    def defender(self):
        self.__defensa += "10" # no estaria bien porque el "10" es con comillas y deberia ser sin comillas

    def embestida(self):
        return self.__ataque()  # no es un metodo, es un atributo, deberia ser return self.__ataque

    def reparar_armadura(self):
        self.__armadura += 20  # la clase no tiene atributo armadura, quizas queria self.__defensa

class Arquero(FichaBase):

    def __init__(self, clase, vida, ataque, defensa,
                 punto_mov, rango, danio, flechas, x, y):

        super().__init__(clase, vida) # esta mal por que faltan los demas atributos

        self.__flechas = flechas

    def disparar(self):
        self.__flechas -- # esta mal porque si quisiera que se resten las flechas o algo deberia poner un numero o algo (ej: self.__flechas -= 1)
        print("Flecha")

    def lluvia_flechas(self):
        self.__flechas -= cinco # no esta bien , deberia ser numero directamente (ej: 5)

    def recargar(self):
        self.__flechas += 10 # se podria añadir un mensaje de confirmacion

class Curandero(FichaBase):

    def curar(self, aliado):
        aliado.vida += vefloate #esta mal porque deberia ir en numero , no en palabra. ademas que esta mal definido
        self.__energia -= 5  # la clase no tiene energia, deberia crearlo

    def bendecir(self, aliado):
        aliado.ataque =+ 5  # operador incorrecto, deberia ser +=

    def descansar(self):
        self.__energia = self.__energia + # no esta bien (falta el valor a sumar)

class Asesino(FichaBase):

    def esconderse(self):
        self.__ = False

    def aparecer(self):
        self.__visble = True  # error de tipeo, deberia ser self.__

    def ataque_sorpresa(self):
        return danio * 2 # aca esta mal porque deberia ser algo como tal vez , self.__danio * 2

class General(FichaBase):

    def ataques(self):
        return self.__danio + ataque #esta mal porque deberia ser self.__ataque

    def potenciador_cercano(self, ataque_aliado):
        return ataque_aliado * "0.10" # esta mal porque deberia ser numero , no palabra

    def potenciador_lejano(self, ataque_aliado):
        return ataque_aliado * 0,05 # aca esta mal porque es 0.05 (con punto)

    def ordenar_avance(self):
        print("Avancen")

    def ordenar_retirada(self):
        prin("Retirada") # aca estaria mal porque falta una 't' para print

#################################ESTO NO!##############################################################
        movio = False

        if store.jugador_x < store.destino_x: # no va a funcionar porque se debe haber definido antes (store no existe)
            store.jugador_x += 1
            movio = True

        elif store.jugador_x > store.destino_x:
            store.jugador_x -= 1
            movio = True

        elif store.jugador_y < store.destino_y:
            store.jugador_y += 1
            movio = True

        elif store.jugador_y > store.destino_y:
            store.jugador_y -= 1
            movio = True


        for unidad in unidades: # no esta bien ya que no hay un diccionario de unidades o una lista de unidades

            if (unidad. and
                unidad.x == store.jugador_x and
                unidad.y == store.jugador_y):

                renpy.notify(
                    "Encontraste un " + unidad.clase
                )

        return movio


        $ renpy.pause(1.0) # no va a funcionar porque se debe de poner un init python

#============================================================================================================================
# CODIGO CORREGIDO (en realidad es mi floatento de corregir)
#============================================================================================================================

class FichaBase:
    def __init__(self, clase, vida, ataque, defensa,punto_mov, rango, danio, x, y): # aca estan los atributos

        self.__clase     = clase
        self.__vida      = vida
        self.__ataque    = ataque # aca esta mal escrito, es self.__ataque  (ya corregido)
        self.__defensa   = defensa # aca esta mal escrito, es self.__defensa (ya corregido)
        self.__punto_mov = punto_mov
        self.__rango     = rango
        self.__danio      = danio
        self.__x         = x # aca esta mal el =, esta demas (ya corregido, puse =)
        self.__y         = y
        self.__   = "True"  # podria ser booleano

    def mover(self,x, y): # aca falta el self (ya agregado)
        self.__x = x
        self.__y = y # esta mal porque tiene un = demas (ya corregido, puse =)

    def recibir(self, danio):
        self.__vida =- danio  # operador incorrecto (deberia ser -=)
        return self.__vida #  podria agregar como que devuelve la vida (ok)

    def esta_vivo(self):
        return self.__vida> 0 # aca esta mal escrito vidas, es vida (ya corregido)

    def mostrar_info(self):
        print(self.__clase) # aca si quiero imprimir el clase, deberia ser self.__clase (ya corregido)
        print(self.__vida)

    def estar_vivo(self):  # con esto compruebo si esta vivo el personaje
        return self.__vida > 0  # si esta vivo, funciona.

    def mostrar_estadisticas(self):
        print(
            f"La clase del personaje es:{self.__clase},la vida del personaje es:{self.__vida},ATQ:{self.__ataque},DEF:{self.__defensa},RANGO:{self.__rango},PTOS DE MOVIMIENTOS:{self.__punto_mov}"
        )

    def mostrar_vida(self):
        print(
            f"La clase del personaje es:{self.__clase},la vida del personaje es:{self.__vida},ATQ:{self.__ataque},DEF:{self.__defensa}"
        )
        # aca devuelvo lo que por ahora quiero mostrar , como la vida, magia, ataque, ataque especial


class Mago(FichaBase):
    def __init__(self, clase, vida, ataque, defensa,punto_mov, rango, danio, magia, x, y):
        super().__init__(clase, vida, ataque, defensa,punto_mov,rango, danio,x,y) # no va a funcionar porque le falta el atributo y (pero ya lo puse)
        self.__magia = magia

    def ataque_basico(self): #le falta dos puntos : (ya agregado)
        print("Bola de fuego")

    def ataque_especial(self):
        print(self.__danio) # esta mal escrito, danioo tiene una o demas, asi que deberia ser danio, podria agregar que uso ataque especial

    def potenciador(self):
        return self.__magia *10 # esta mal, dividi la magia del mago (cambie / por *)

    def recuperar_magia(self):
        self.__magia = self.__magia + 15 # le falta un return o print de recuperar magia y ademas encima que no se actualiza la magia , deberia ser self.__magia = self.__magia + 15 (ya corregido)

class Guerrero(FichaBase):

    def defender(self):
        self.__defensa += 10 # no estaria bien porque el "10" es con comillas y deberia ser sin comillas, esta mal. (ya corregido)

    def embestida(self):
        return self.__ataque  # me parece sosprechoso (saco los parentesis)

    def reparar_armadura(self):
        self.__armadura += 20 # se puede redefinir como self.__defensa (pero no lo hago)

class Arquero(FichaBase):

    def __init__(self, clase, vida, ataque, defensa,punto_mov, rango, danio, flechas, x, y): # este es el hijo
        super().__init__(self,clase, vida, ataque, defensa,punto_mov, rango, danio, x, y) # esta mal por que faltan los demas atributos (el self extra)
        self.__flechas = flechas

    def disparar(self):
        self.__flechas -= 1 # esta mal porque si quisiera que se resten las flechas o algo deberia poner un numero o algo
        print("Flecha")

    def lluvia_flechas(self):
        self.__flechas -= 5 # no esta bien , deberia ser numero directamente, se puede poner un --1

    def recargar(self):
        self.__flechas += 10 # se podria añadir un mensaje de confirmacion

class Curandero(FichaBase):

    def curar(self, objetivo):

        objetivo += 20 #esta mal porque deberia ir en numero , no en palabra. ademas que esta mal definido. Se podria poner algun mensaje de confirmacion
        self.__energia -= 5
        return objetivo

    def bendecir(self, objetivo):

        objetivo =+ 5 # se que esta mal pero me suena aliado_ataque = self.__ataque + 5
        return objetivo

    def descansar(self):
        self.__energia = self.__energia + 30 # no esta bien, agrego 10

class Asesino(FichaBase): #faltaba poner un def y un super (ya lo agregue implicitamente)
    # aca faltaria __init__ y super para heredar bien
    def esconderse(self):
        self.__ = False

    def aparecer(self):
        self.__visble = True  # error de tipeo

    def ataque_sorpresa(self):
        return self.__ataque * 2


class General(FichaBase):

    def ataque(self):
        return self.__danio + self.__ataque #esta mal porque deberia ser self.__ataque (ya corregido)

    def potenciador_cercano(self, ataque_aliado):
        return ataque_aliado * 0.10 # esta mal porque deberia ser numero , no palabra

    def potenciador_lejano(self, ataque_aliado):
        return ataque_aliado * 0.05 # aca esta mal porque es 0.05

    def ordenar_avance(self):
        print("Avancen")

    def ordenar_retirada(self):
        print("Retirada") # aca estaria mal porque falta una 't' para print (ya corregido)

#comentario, ojo puede que me haya equivocado o falte alguna correcion, mirenlo y traten de verlo!
#======================================================================================================
# BASE PARA IA
#=====================================================================================================
class IA_Base_Mago:
    def __init__(self): # no necesito atributos para las IAs, por ahora esta es una IA para una sola clase, pero se podria unir todas las IA en un modeulo
        pass  # agregue pass para que no este vacio

        def evalua_situacion_magia(self,objeto,enemigo):
            if objeto.mana < 10:
                objeto.recuperar_magia()
            else:
                objeto.ataque_especial()#falta pasarle el argumento de jugador (deberia ser enemigo)

        def evalua_situacion_vida(self,objeto):
            if objeto.vida <40:
                objeto.defenderse()#no hace falta jugador
            else:
                self.__evalua_situacion_magia(objeto,enemigo)
                objeto.ataque_basico()