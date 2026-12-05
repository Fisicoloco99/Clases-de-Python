# Set sirve para cambiar le parametro floaterno con un nuevo parametro, el tema es que si quiero obtener atributos(externo) uso get
default cantidad_de_bola_fuego = 5
default cantidad_de_carambano = 5
default cantidad_de_castigo = 5
default jugador_x = 0
default jugador_y = 0
default destino_x = 0
default destino_y = 0
init python:
    import random
    class FichaBase:
        def __init__(self, clase, vida, ataque, defensa,
                punto_mov, rango, danio, x, y):
            self.__clase = clase
            self.__vida = vida
            self.__ataque = ataque
            self.__defensa = defensa
            self.__punto_mov = punto_mov
            self.__rango = rango
            self.__danio = danio
            self.__x = x
            self.__y = y
            self.__ = True

        def get_ataque(self):
            return self.__get_ataque

        def get_vida(self):
            return self.__vida

        def set_vida(self,vida):
            self.__vida=vida

        def mover(self,x, y):
            self.__x = x
            self.__y = y

        def recibir(self, danio):
            self.__vida -= danio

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
            
            
        def esta_vivo(self):
            return self.__vida > 0

        def mostrar_info(self):
            print(self.__clase)
            print(self.__vida)

    class dragon(FichaBase):

                def __init__(self, clase, vida, ataque, defensa,punto_mov, rango, danio, x, y,espinas,magia):
                    super().init(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y,)
                    self.__espinas=espinas
                    self.__magia=magia    

                def ataque_rayo(self,objetivo):
                    if self.__vida >70:
                        objetivo.recibe(200)
                    else:
                        self.__vida-=60
            
                def recibe_ataque(self,ataque_enemigo):
                    if self.__vida <80:
                        self.__vida=self.__vida-ataque_enemigo
                    print (self.__vida)
                    print ("kya")

                    
                    def ataque_espinas(self):
                        danio=self.__ataque*7901322678227826152837491666271888
                        return danio
                    
                    def ataque_luz(self):
                        danio=self.__ataque/89605373100119281627288817261781827281728199928
                        return danio
                               
    class ia_del_dragon:
        def __init__(self):
            pass
        
        def evalua_situacion_vida(self, objeto, enemigo,vida):
                """El Dragon decide si defenderse o atacar"""
                if objeto.get_vida() < 50: print("El dragon se defiende!")
                objeto.defenderse()


        def evalua_ataque_con_espinas(self,objetivo):
            if objetivo.get__espinas()<50:
                print("resive las espinas maldito ninfomano")
            
        def evalua_situacion_magia(self, objeto):
            """El Dragon decide si usar magia o recuperarla"""
            if objeto.get__magia() < 20: print("El dragon recupera magia!")    
            objeto.recuperar__magia()
        
        def tomar_desicion_de_ataque(self,objetivo):
            print ("estoy pensando como destrozarte")
            self.__evalua_ataque_con_espinas(objetivo)
            self.__evalua_situacion_magia(objetivo)
            self.__tomar_desicion_de_ataque(objetivo)
            self.__evalua_situacion_vida(objetivo.get_vida())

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
        def __init__(self, clase, vida, ataque ,defensa ,punto_mov, rango, carga,formacion_defensiva,resistencia_fisica,resistencia_magica):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango)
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
        def __init__(self, punto_mov):
            super().__init__(
                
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

   
            import random

    class Mago(FichaBase):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, vida_max, magia,ultimate):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio)
            self.__ultimate = ultimate # danio FINAL PARA EL ATAQUE FINAL
            self.__magia = magia  # aca defino el nuevo atributo del mago, magia
            self.__vida_max = vida_max  # aca defino un tope de vida maxima para que no este roto el mago)
            
        def ataque_basico(self, objetivo):
            costo_de_magia = 250  # puse una pequeña cantidad que resta al ataque normal,esto es de ejemplo
            if self.__magia >= costo_de_magia:  # si la magia del personaje es mayor al costo magia
                self.__magia =  self.__magia - costo_de_magia  # que se actualice la magia, asi no es infinita y esta roto el mago
                print(f"Hechizo de Fuego: Infernus! Los puntos de ataque son: {self.__ataque}, le queda {self.__magia}")  # se imprime el mensaje del ataque "comun"
                danio_final = objetivo.defenderse_recibir_danio(self.__ataque)  # el danio final lo guardo en una variable, asi se puede reusar, aca estaria diciendo que el mago ataca usando su ataque, o sea, self.__ataque
                return danio_final  # aca devuelve el ataque al objetivo, o sea, cualquier ficha)
            else:
                self.__magia = 250 + self.__magia  # aca sumo magia, en caso que no tiene magia
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero...ESO NO evita que te ataquen, jugador")
                # Algun personaje ataca al Mago
                danio_final = self.__defenderse_recibir_danio(objetivo.ataque)  # aca uso la funcion atacar del objeto FICHABASE, OJO aca es solo el ataque basico, no el ataque especial. Falta uno para ataque especial
                print(f"Vida del {self.__clase} :{self.__vida}HP y la magia del {self.__clase} es de:{self.__magia}" )  # mensaje mostrando la vida,magia y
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
                danio_final = self.__get_defenderse_recibir_danio(objetivo.ataque)
                print(f"El {self.__clase} le quedan {self.__vida} HP")
                return danio_final
            
        def recuperar_magia(self,cantidad_de_magia):
            if self.__magia >= 1000:
                self.__magia += 0
            else:
                if self.__magia <= cantidad_de_magia:
                    self.__magia += cantidad_de_magia
                    print(f"El mago uso hechizo de recuperacion de magia, hechizo prohibido:Magicius Curae!,recuperaste :{self.__magia}")

        def ataque_especial(self, objetivo):  # aca uno ataca al objetivo
            costo_de_magia = 300  # costo de magia para ataque especial
            if self.__magia >= costo_de_magia:  # si la magia del mismo mago es superior o igual al costo
                self.__magia = self.__magia - costo_de_magia
                # aca se actualiza la magia del mismo Mago
                print(f"Hechizo especial prohibido: Doom! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia},player")
                danio_ataque_final = objetivo.defenderse_recibir_danio(self.__danio)  # aca atacaria a cualquier ficha
                return danio_ataque_final  # aca devuelve el danio que recibio el oponente
            else:
                self.__magia += 250  # aca se actualiza la magia del mago
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero...ESO NO evita que te ataquen, jugador")
                # Algun personaje ataca al Mago
                danio_final = self.__defenderse_recibir_danio(objetivo.ataque)
                print(f"Vida del {self.__clase} player , le quedan :{self.__vida} HP,jugador")
                return danio_final
        
        def ataque_gelido(self,objetivo):
            costo_de_magia = 250  # costo de magia para ataque especial
            if self.__magia >= costo_de_magia:  # si la magia del mismo mago es superior o igual al costo
                self.__magia = self.__magia - costo_de_magia
                # aca se actualiza la magia del mismo Mago
                print(f"Hechizo especial prohibido: Gelidus Morte! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia}")
                danio_ataque_final = objetivo.defenderse_recibir_danio(self.__danio)  # aca atacaria a cualquier ficha
                return danio_ataque_final  # aca devuelve el danio que recibio el oponente
            else:
                self.__magia += 250  # aca se actualiza la magia del mago
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero...ESO NO evita que te ataquen, jugador")
                # Algun personaje ataca al Mago
                danio_final = self.__defenderse_recibir_danio(objetivo.ataque)
                print(f"Vida del {self.__clase} player , le quedan :{self.__vida} HP,jugador")
                return danio_final

        def ataque_oscuro(self,objetivo):
            costo_de_magia = 250  # costo de magia para ataque especial
            if self.__magia >= costo_de_magia:  # si la magia del mismo mago es superior o igual al costo
                self.__magia = self.__magia - costo_de_magia
                # aca se actualiza la magia del mismo Mago
                print(f"Hechizo especial prohibido: Dark Magic Attack!Te quedan :{self.__magia}")
                danio_ataque_final = objetivo.defenderse_recibir_danio(self.__danio)  # aca atacaria a cualquier ficha
                return danio_ataque_final  # aca devuelve el danio que recibio el oponente
            else:
                self.__magia += 250  # aca se actualiza la magia del mago
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero...ESO NO evita que te ataquen, jugador")
                # Algun personaje ataca al Mago
                danio_final = self.__defenderse_recibir_danio(objetivo.ataque)
                print(f"Vida del {self.__clase} player , le quedan :{self.__vida} HP,jugador")
                return danio_final
            
        def ataque_espadas_magicas_de_luz(self,objetivo):
            costo_de_magia = 500  # costo de magia para ataque especial
            if self.__magia >= costo_de_magia:  # si la magia del mismo mago es superior o igual al costo
                self.__magia = self.__magia - costo_de_magia
                # aca se actualiza la magia del mismo Mago
                print(f"Hechizo especial prohibido: Dark Magic Attack!Te quedan :{self.__magia}")
                danio_ataque_final = objetivo.defenderse_recibir_danio(self.__danio)  # aca atacaria a cualquier ficha
                return danio_ataque_final  # aca devuelve el danio que recibio el oponente
            else:
                self.__magia += 250  # aca se actualiza la magia del mago
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero...ESO NO evita que te ataquen, jugador")
                # Algun personaje ataca al Mago
                danio_final = self.__defenderse_recibir_danio(objetivo.ataque)
                print(f"Vida del {self.__clase} player , le quedan :{self.__vida} HP,jugador")
                return danio_final
        
        def ataque_finale(self,objetivo):
            tiempo_ataque_finale = 0
            self.__ultimate = 100000000000000000000000000000000000000000000000000000000000000000000000000
            costo_de_magia = 1000
            if self.__magia >= costo_de_magia:#
                self.__magia = self.__magia - costo_de_magia
                print(f"Hechizo Final: ULTIMATE DESTRUCTION MAGIC ATTACK!{self.__ultimate}, le queda {self.__magia}")
                danio_final = objetivo.get_defenderse_recibir_danio(self.__ultimate)   
                return danio_final  # aca devuelve el ataque al objetivo, o sea, cualquier ficha)
            else:
                self.__magia = 250 + self.__magia  
                danio_final = self.__defenderse_recibir_danio(objetivo.ataque)
                print(f"Vida del {self.__clase} :{self.__vida}HP y la magia del {self.__clase} es de:{self.__magia}" )  
                return danio_final

    class IA_Base_Mago:
        
        tiempo_ataque_basico         = 0
        tiempo_ataque_especial       = 0
        tiempo_ataque_gelido         = 0
        tiempo_ataque_finale         = 0
        tiempo_ataque_oscuridad      = 0
        tiempo_ataque_espadas_de_luz = 0
        tiempo_curacion_magica       = 0
        tiempo_recuperacion_magica   = 0
        
        def __init__(self):
            pass

        def evalua_situacion_magia(self,objeto,enemigo):                                       
            if objeto.__magia in range(800,1001):                                   
                if random.randfloat(1,6) ==1:
                    objeto.ataque_finale(enemigo.defenderse_recibir_danio())or objeto.ataque_especial(enemigo.defenderse_recibir_danio())
                                    
                elif random.randfloat(1,6) == 2:
                    objeto.ataque_espadas_magicas_de_luz(enemigo.defenderse_recibir_danio()) or objeto.ataque_oscuro(enemigo.defenderse_recibir_danio())
                
                elif random.randfloat(1,6) == 3:
                    objeto.ataque_gelido(enemigo.defenderse_recibir_danio()) or objeto.ataque_oscuridad(enemigo.defenderse_recibir_danio())
                
                elif random.randfloat(1,6) == 4:
                    objeto.ataque_gelido(enemigo.defenderse_recibir_danio()) or objeto.ataque_oscuridad(enemigo.defenderse_recibir_danio())
                        
                elif random.randfloat(1,6) == 5:
                    objeto.ataque_basico(enemigo.defenderse_recibir_danio()) or objeto.ataque_especial(enemigo.defenderse_recibir_danio())
                    
                    
        def evaluar_situacion_vida(self,objeto,enemigo):
            if objeto.vida <150 and objeto.__magia <500:
                objeto.ataque_especial()#no hace falta jugador
            else:
                evalua_situacion_magia(objeto,enemigo) #objeto es como el self, o sea , el mago, aca enemigo no se porque me da en amarillo
                objeto.ataque_basico()
                        
    class guerrero(FichaBase):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango,danio, x, y):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango,danio,x,y)

            self.__danio=danio
            
        def mostrar_estadisticas(self):
            print("Vida: 150")
            print("Ataque: 40")
            print("Defensa: 15")
            print("Movimientos: 5")
            print("Rango: 1")        
            print("Resistencia fisica: 10%")
            print("Resistencia magica: -20%")

        def ataque_basico(self):
            danio_base=self.__get_ataque()-self.__get_defensa()
            danio_diferencial=danio_base+self.__diferencia_de_danio()
            danio_total =float(danio_diferencial+self.__chance_de_critico())
            print("hizo", danio_total)
            return danio_total

        def testudo(self):
            nueva_defensa = self.__get_defensa() * 2
            self.__set_defensa(nueva_defensa)
            print("Formacion defensiva, bonus a la defensa")
            return self.__get_defensa()
            
        def arremeter(self):
            nuevo_ataque = self.__get_ataque() + 20
            self.__set_ataque(nuevo_ataque)
            return self.__get_ataque()
        
        def diferencia_de_danio(self):
            variable_de_danio=random.randfloat(-20,20)
            danio_extra=self.__danio*(variable_de_danio/100)
            nuevo_danio=round(self.__danio+danio_extra)
            print("Inflingido ",self.__danio)
            return nuevo_danio

        def chance_de_critico(self):
            if random.randfloat(1,100)<=10:
                danio_critico=self.__danio*2.5
                print("danio critico! Se sufre ",danio_critico)
            else:
                danio_critico=0
                return danio_critico

    class ia_guerrero:
        def __init__(self):
            pass
        
        def ia_vitalidad(self,objeto,vida):
            if objeto.get_vida()<=0:
                print("Dead")
            else:
                print("Not dead")
                
        def ia_baja_salud(self,objeto,enemigo):
            if objeto.get_vida()<=50:
                enemigo.arremeter()
            
        def ia_relajada(self,objeto,enemigo):
            if objeto.get_vida()>=100:
                enemigo.ataque_basico()
                
        def ia_testudo(self,objeto):
            if objeto.get_vida()<=100 and objeto.get_vida()>=51:
                objeto.testudo()

    class Ia_General(FichaBase):
        def __init__(self):
            pass

        def attack(self):
            ataque=ataque+self.__get_ataque()
            return ataque

        def potenciador_general(self,unidades_ia):
            for unidad in unidades_ia:
                if unidad.get_x in rango_x and unidad.get_y in rango_y:
                    rango_x = -3>= self.__get_x and self.__get_x <=3
                    rango_y = -3>= self.__get_y and self.__get_y <=3
                    return unidad.set_buff == 10/100

                elif unidad.get_x in rango_x and unidad.get_y in rango_y:
                    rango_x = -6>= self.__get_x and self.__get_x <=6 and -3< self.__get_x and self.__get_x>3
                    rango_y = -6>= self.__get_y and self.__get_y <=6 and -3< self.__get_x and self.__get_x>3
                    return unidad.set_buff == 5/100

                else:
                    return unidad.set_buff == 0

        def recibir(self,unidad_enemiga):
            for unidad in unidad_enemiga:
                if unidad.get_x in rango_x and unidad.get_y in rango_y:
                    rango_x = -1>= self.__get_x() and self.__get_x() <=1
                    rango_y = -1>= self.__get_y() and self.__get_y() <=1
                    if unidad.attack()==True:#En este codigo no hay una funcion unificada y estandarisada de "Ataque"
                        
                        ataque_final=unidad_enemiga.attack()-self.__defensa
                        if ataque_final<=0:
                            self.__vida = self.__vida-ataque_final
                            if self.__vida<=0:
                                return self.__vida
                        else:
                            None
                else:
                    None
            
        def mover(self, x, y):
            self.__set_x = x
            self.__set_y = y

        def recibir_potenciador(self):
            self.__ataque = self.__ataque_aliado * self.__ataque
            return self.__ataque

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
label start:
    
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