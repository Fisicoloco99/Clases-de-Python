default jugador_x = 0
default jugador_y = 0

default destino_x = 0
default destino_y = 0

init python:
    
    import random

    class FichaBase:
        def _init_(self, clase, vida, ataque, defensa, punto_mov, rango, danio,x,y,ataque_aliado):
            self.__clase = clase            # Nombre de la unidad
            self.__vida = vida              # Vida actual
            self.__ataque = ataque          # Puntos de ataque base
            self.__defensa = defensa        # Puntos de defensa
            self.__punto_mov = punto_mov    # Movimiento por turno
            self.__rango = rango            # Alcance de ataque
            self.__danio = danio            # danio base (para ataques especiales)
            self.__x=x                      # Posicion de personajes
            self.__y=y
            self.__ataque_aliado = ataque_aliado    # ataque aliado de personajes
            self.__turnos = turnos                  # para ver los turnos
            self.__cooldown  = cooldown             # para el cooldown de los turnos
        
        def recibir_defenderse(self, danio,ataque_recibido):
            danio_final = ataque_recibido - self.__defensa
            
            if danio_final < 0:
                danio_final = 0
                return danio_final
                
            self.__vida = self.__vida - danio_final
            
            if self.__vida < 0:
                self.__vida = 0
                return self.__vida
            
            
        def recibir_potenciador(self):
            self.__ataque = self.__ataque_aliado * self.__ataque
            return self.__ataque
            
            
        
        def mover(self, x, y):
            self.__x = x
            self.__y = y


        def mostrar_info(self):
            """Muestra informacion completa de la ficha."""
            print(f"Clase:{self.__clase}, HP:{self.__vida}/{self.__max_vida}, ATK:{self.__ataque}, "
                f"DEF:{self.__defensa}, PTO MOV:{self.__punto_mov}, RANGO:{self.__rango}, danio:{self.__danio}")

    class General(FichaBase):
        
            def potenciador_cercano(self, ataque_aliado,x,y):
                #si el personaje aliado esta a menos de tres metros hay un bonificador de 10%
                if x in rango_x and y in rango_y:
                    rango_x = -3>= self.__x and self.__x <=3
                    rango_y = -3>= self.__y and self.__y <=3
                return ataque_aliado == 0.10

            def potenciador_lejano(self, ataque_aliado,x,y):
                if x in rango_x and y in rango_y:
                    rango_x = -8> self.__x and self.__x <=8
                    rango_y = -8>= self.__y and self.__y <=8
                return ataque_aliado == 0.05


    class Mago(FichaBase):
        
        def __init__(self, clase, vida, ataque, defensa,
            punto_mov, rango, danio, magia, x, y):

            super(). __init__(self,clase,vida,ataque,defensa,punto_mov,rango,danio,x,y)
            self.__magia = magia
        def ataque_basico(self):
            print("El mago dio un palaso")
            self.__danio
            return self.__danio

        def bola_fuego(sefl):
            print("Bola de fuego!")
                
            if cantidad_de_bola_fuego<=0:
                self.__magia
                cantidad_de_bola_fuego=cantidad_de_bola_fuego-1
                return self.__magia
            else:
                print("ya no te quedan puntos de bola de fuego")
        
        def ataque_hielo(self):
                
            if cantidad_de_carambano<=0:
                print("Carambano")
                self.__magia
                return magia
            else:
                print("ya no te quedan puntos de carambano")

        def ataque_castigo(self):
                
            if cantidad_de_castigo<=0:
                print("castigo")
                self.__magia=self.__magia*0,15
                self.__magia
                return magia
            else:
                print("ya no te quedan puntos de castigo")      
        
        def proteccion(self):
            self.__defensa
            ataqua=ataqua-defensa
            
            return ataqua

    class General(FichaBase):

        def ataques(self):
            return self.__danio + self.__ataque

        def potenciador_cercano(self, ataque_aliado):
            return ataque_aliado * 0.10

        def potenciador_lejano(self, ataque_aliado):
            return ataque_aliado * 0.05

    class guerrero(FichaBase):
        def _init_(self, clase, vida, ataque ,defensa ,punto_mov, rango, carga,formacion_defensiva,resistencia_fisica,resistencia_magica):
            super()._init_(clase, vida, ataque, defensa, punto_mov, rango)
            self.__carga=carga
            self.__formacion_defensiva=formacion_defensiva
            self.__resistencia_fisica=resistencia_fisica
            self.__resistencia_magica=resistencia_magica
        def mostrar_estadisticas():
            print("Vida: 150")
            print("Ataque: 40")
            print("Defensa: 15")
            print("Movimientos: 5")
            print("Rango: 1")        
            print("Carga: Si")
            print("Testudo: Si")
            print("Resistencia fisica: 10%")
            print("Resistencia magica: -20%")
            
        def ataque_basico(self,ataque,defensa):
            danio=ataque-defensa
            print ("hizo",danio)
            return danio

        def testudo(self,defensa):
            defensa=defensa*2
            self.__defensa=defensa
            print("Formacion defensiva, bonus a la defensa")
            return defensa
        
        def arremeter(self,distancia,danio):
            carga=danio*distancia
            print(carga)
            return carga
        
        def diferencia_de_danio(self,danio):
            variable_de_danio=random.randfloat(-20,20)
            danio_extra=danio*(variable_de_danio/100)
            nuevo_danio=round(danio+danio_extra)
            print("Inflingido ",danio)
            return nuevo_danio

        def chance_de_critico(self,danio):
            critico=random.choice(1,100)
            if critico>=10:
                danio=danio*2.5
                print("danio critico! Se sufre ",danio)
                return danio
        
  
    class Arquero(FichaBase):
        def _init_(self, punto_mov):
            super()._init_(
                
                clase="Arquero",
                vida=70,
                ataque=75,
                defensa=45,
                punto_mov=punto_mov,
                rango=4
            )
            
            self.__flechas=20
            self.__flecha_especial=1

            
        def disparar_flechas(self,ataque):

            if self.__flechas>0:
                self.__flechas-=1
                return self.__ataque, "Flecha disparada. Flechas restantes",self.__flechas
            return "Te quedaste sin flechas"
        
        def flechita_especial(self,ataque):
            if self.__flecha_especial >= 1:
                self.__flecha_especial -= 1
                return self.__ataque*1.5,"Flecha de fuego disprada"
            print("Ya no tienes Flechas especiales")            


    class Lich(FichaBase):

        def __init__(self, clase, vida, ataque, defensa,
            punto_mov, rango, danio, magia, x, y):

            super(). __init__(
                clase,
                vida,
                ataque,
                defensa,
                punto_mov,
                rango,
                danio,
                x,
                y
            )
            self.__magia = magia
    
        def ataque_a_enemigo(self):
            ataque_e=80
            print("danio convertivo al Mago de fede:", ataque_e)
            return ataque_e 
            #la imagen que tiene que dar es que el ataque tiene que ser con goblins esqueletos o cabezas de goblins 
        def defensa(self,ataque_e):
            prota.vida = prota.vida - (ataque_e // 2)
            print(f"Te defendiste. Recibiste {ataque_e // 2} de danio. Vida actual: {prota.vida}")
            return prota.vida    
        #puede ser una capa con calavera o una calavera gigante
        def pocion_de_vida(self):
            vida=random.randfloat(20,90)
            self.__vida += vida
            print("el lich se esta papoteando")
        #se toma la sangre de un goblin y se cura
        def levantar_muertos(self):
            if self.__punto_mov >= 5:
                guerrero(self.__x+1,self.__y-1)
            #hace la imagen de solo leveling cuando aparece
            else: print("insuficiente mana")

        def drenar_vida(self):
            if self.__punto_mov >= 5:
                danio=self.__atacar+self.__magia
                self.__vida+=danio
                print("El lich a usado el chupamatracas")

                return(danio)

        def aura_mortal(self):
            print(f"el lich emite su aura magica mortal")
            return self.__magia*0.15+self.__ataque()

        def ataque_basico(self):
            print(f"Orbe de sombras! Los puntos de ataque son: {self.__ataque}")
            return self.__ataque

   



  
    

    unidades = [

        

    ]


    def click_casilla(x, y):
        store.destino_x = x
        store.destino_y = y


    def actualizar_movimiento():

        movio = False

        if store.jugador_x < store.destino_x:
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

        for unidad in unidades:

            if (unidad. and
                unidad.x == store.jugador_x and
                unidad.y == store.jugador_y):

                renpy.notify(
                    "Encontraste un " + unidad.clase
                )

        return movio






default pepemago = Mago("pepe el mago",100,20,10,4,3,30,50,7,8)
default juan = Lich("JUAN ALEANDRO MIGUEL DEL MONTE ANTIGUO SABATICO",100,20,10,4,3,30,7,4,2)
label start:

   
    scene black
    menu:

        "turno de [juan.clase]"


        "ataque_basico":
            $ pepemago.recibe(juan.ataque_basico())
           

        "ataque basico":
            $ pepemago.recibe(juan.aura_mortal())
           

        "drenar vida":    
            $ pepemago.recibe(juan.drenar_vida())
            
        "poscion de vida":
            $ juan.pocion_de_vida()

    


    menu:

        
        "turno de [juan.clase]"


        "bola de fuego":
            $ juan.recibe(pepemago.bola_fuego())
           

        "aura mortal":
            $ juan.recibe(pepemago.ataque_castigo())
           

        "drenar vida":    
            $ juan.recibe(pepemago.ataque_hielo())
            
        "poscion de vida":
            $ juan.recibe(pepemago.ataque_basico())

screen tablero():

    modal True

    timer 0.10 repeat True action Function(actualizar_movimiento)

    fixed:

       
        for fila in range(8):
            for columna in range(10):

                button:
                    xpos columna * 64
                    ypos fila * 64
                    xsize 64
                    ysize 64
                    background "#AAAAAA"
                    action Function(click_casilla, columna, fila)

        
        for x in range(11):

            add Solid("#000000"):
                xpos x * 64
                ypos 0
                xsize 1
                ysize 512

        
        for y in range(9):

            add Solid("#000000"):
                xpos 0
                ypos y * 64
                xsize 640
                ysize 1

        
        for unidad in unidades:

            if unidad.:

                frame:
                    xpos unidad.x * 64 + 4
                    ypos unidad.y * 64 + 4
                    xsize 56
                    ysize 56

                    if unidad.clase == "General":
                        background "#FF0000"
                    else:
                        background "#00FF00"

      
        frame:
            xpos jugador_x * 64 + 4
            ypos jugador_y * 64 + 4
            xsize 56
            ysize 56
            background "#0000FF"

    key "K_ESCAPE" action Return()