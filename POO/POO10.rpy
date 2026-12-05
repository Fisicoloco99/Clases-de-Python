# ============================================================
# VARIABLES GLOBALES
# ============================================================
default cantidad_de_bola_fuego = 10
default cantidad_de_carambano = 10
default cantidad_de_castigo = 10
default jugador_x = 0
default jugador_y = 0
default destino_x = 0
default destino_y = 0
turno = 1

init python:
    import random

# ============================================================
# FichaBase
# ============================================================
    class FichaBase:
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial):
            self.__clase         = clase
            self.__vida          = vida
            self.__ataque        = ataque
            self.__defensa       = defensa
            self.__punto_mov     = punto_mov
            self.__rango         = rango
            self.__danio        = danio
            self.__x             = x
            self.__y             = y
            self.__       = 
            self.__ataque_aliado = ataque_aliado
            self.__cooldown = turnos_restantes_ataque_especial
                   
        # =========== GETTERS ===========
        def get_ataque_basico(self):
            return self.__ataque
        
        def get_ataque_especial(self):
            return self.__danio

        def get_vida(self):
            return self.__vida

        def get_ataque_aliado(self):
            return self.__ataque_aliado

        def get_rango(self):
            return self.__rango

        def get_clase(self):
            return self.__clase

        def get_puntos_mov(self):
            return self.__punto_mov

        def get_turnos_restantes_de_ataque_especial(self):
            return self.__cooldown

        def get_x(self):
            return self.__x

        def get_y(self):
            return self.__y
        #En caso de no querer las coordenadas por separado, aca dejo una para todo junto
        def get_coordenas(self):
            return (self.__x,self.__y) #Devuelve en forma de punto(estilo matematicas)

        # =========== METODO PARA PASAR TURNO ===========
        def pasar_turnos_restantes(self):
            if self.__cooldown > 0:
                self.__cooldown -= 1

        # =========== MOVERSE ===========
        def mover(self, x, y):
            self.__x = x
            self.__y = y
            print(f"Te has movido {self.__x, self.__y}")

        # =========== SETTERS ===========
        def set_turnos_restantes_de_ataque_especial(self, turnos_restantes_ataque_especial):
            self.__cooldown = turnos_restantes_ataque_especial

        def set_vida(self, vida):
            self.__vida = vida

        def set_ataque_basico(self, ataque_basico):
            self.__ataque = ataque_basico

        def set_ataque_especial(self, danio):
            self.__danio = danio

        def set_puntos_mov(self, punto_mov):
            self.__punto_mov = punto_mov

        # =========== DEFENSA ===========
        def defenderse_recibir_danio(self, danio_recibido):
            self.__defensa = self.__defensa - danio_recibido
            if self.__defensa < 0:
                danio_a_vida = -self.__defensa
                self.__vida = self.__vida - danio_a_vida
                if self.__defensa == 0:
                    self.__defensa += 100
                if self.__vida < 0:
                    self.__vida = 0
                    return danio_a_vida
                else:
                    return 0
            else:
                danio_a_vida = 0
                return danio_a_vida
        
        # =========== POTENCIADOR ===========
        def recibir_potenciador(self):
            self.__ataque = self.__ataque_aliado * self.__ataque
            return self.__ataque

        # =========== ESTA VIVO ===========
        def esta_vivo(self):
            return self.__vida > 0

        # =========== MOSTRAR INFORMACION ===========
        def mostrar_info(self):
            print(f"La clase del personaje:{self.__clase},HP:{self.__vida},ATQ:{self.__ataque},DEF:{self.__defensa},PTO MTOS:{self.__punto_mov}")

#==========================================================================================================================================================
# Dragon
#===========================================================================================================================================================
    class Dragon(FichaBase):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , turnos_restantes_ataque_especial, magia, espinas, escamas_activas, ataque_aliado=1):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial)
            self.set_vida(self.get_vida() * 1.5)
            self.set_ataque_basico(self.get_ataque_basico() * 1.5)
            self.set_ataque_especial(self.get_ataque_especial() * 1.5)
            self.__magia = magia
            self.__espinas = espinas
            self.__escamas_activas = escamas_activas

        def ataque_llamarada_infernal(self, objetivo):
            if self.__magia >= 200:
                self.__magia -= 200
                danio = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                print(f"¡Llamarada infernal! danio: {danio}, Magia restante: {self.__magia}")
                return danio
            else:
                self.set_vida(self.get_vida() - 100)
                print(f"No acertaste tu ataque y perdiste vida, HP: {self.get_vida()}")
                return 0

        def ataque_espinas(self, objetivo):
            if self.__magia >= 200:
                self.__magia -= 200
                danio_espinas = float(self.get_vida() * 10)
                danio_final = objetivo.defenderse_recibir_danio(danio_espinas)
                print(f"¡Ataque de espinas! danio: {danio_final}")
                return danio_final
            else:
                self.set_vida(self.get_vida() - 200)
                print(f"No tenes suficiente magia. Perdes vida. HP: {self.get_vida()}")
                return 0

        def ataque_luz(self, objetivo):
            costo_de_magia = 100
            if self.__magia >= costo_de_magia:
                self.__magia -= costo_de_magia
                print(f"Ataque rayo luz draconica! ATK: {self.get_ataque_basico()}, Magia restante: {self.__magia}")
                danio = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                return danio
            else:
                self.set_vida(self.get_vida() - 200)
                self.__magia += 250
                print("No posees suficiente magia")
                print("Magia recargada, pero te atacan!")
                self.mostrar_info()
                return 0

        def vuelo_dragon(self, x, y):
            if self.__magia >= 300:
                self.__magia -= 300
                self.set_puntos_mov(self.get_puntos_mov() - 2)
                print(f"El dragon vuela! Magia restante: {self.__magia}")
                return True
            else:
                print("No tenes suficiente magia para volar")
                return False

        def escamas_reflectantes(self, objetivo):
            if self.__magia >= 30:
                self.__magia -= 30
                self.__escamas_activas = 2
                print("¡Escamas reflectantes activadas! Reflejaras danio los próximos 2 turnos.")
                return True
            else:
                self.set_vida(self.get_vida() - 20)
                print(f"No tienes suficiente magia. Perdes vida. HP: {self.get_vida()}")
                return False

        def recibir_danio(self, danio_recibido, objetivo=None):
            danio_a_vida = super().defenderse_recibir_danio(danio_recibido)
            if self.__escamas_activas > 0 and objetivo is not None:
                danio_reflejado = float(danio_recibido * 0.3)
                print(f"Las escamas reflejan el danio recibido, danio reflejado: {danio_reflejado}")
                objetivo.defenderse_recibir_danio(danio_reflejado)
            return danio_a_vida

        def regeneración_dragon(self):
            if self.__magia >= 0 and self.get_vida() > 0:
                vida_restaurada = self.get_vida() * 0.9999
                self.set_vida(self.get_vida() + vida_restaurada)
                print(f"¡El dragon se regenera! HP: {self.get_vida()}")
            return True

# ============================================================
# General
# ============================================================
    class General(FichaBase):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_finale, ataque_aliado, turnos_restantes_ataque_especial, energia, tiempo_ataque_finale):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial)
            self.__energia = energia
            self.__ataque_finale = ataque_finale
            self.__tiempo_ataque_finale = tiempo_ataque_finale   

        def potenciador_cercano(self, aliado):
            distancia_x = abs(self.get_x() - aliado.get_x())
            distancia_y = abs(self.get_y() - aliado.get_y())
            if distancia_x <= 3 and distancia_y <= 3:
                nuevo_ataque = aliado.get_ataque_basico() * 2.05
                aliado.set_ataque_basico(nuevo_ataque)              
                print(f"¡Potenciador cercano! {aliado.get_clase()} ahora tiene ATQ: {nuevo_ataque}")
                return nuevo_ataque
            else:
                print(f"{aliado.get_clase()} esta demasiado lejos")
                return aliado.get_ataque_basico() * 0.05

        def potenciador_lejano(self, aliado):
            distancia_x = abs(self.get_x() - aliado.get_x())
            distancia_y = abs(self.get_y() - aliado.get_y()) # PARECIDO A DISTANCIA MANHATTAN
            if distancia_x <= 8 and distancia_y <= 8:
                nuevo_ataque = aliado.get_ataque_basico() * 1.05
                aliado.set_ataque_basico(nuevo_ataque)
                print(f"¡Potenciador lejano! {aliado.get_clase()} ahora tiene ATQ: {nuevo_ataque}")
                return nuevo_ataque
            else:
                print(f"{aliado.get_clase()} esta demasiado lejos")
                return aliado.get_ataque_basico() * 0.02

        def espada(self, objetivo):  
            costo_de_energia = 100
            if self.__energia >= costo_de_energia:
                self.__energia -= costo_de_energia
                print(f"Corte Mortal! ATK:{self.get_ataque_basico()}, Energia restante:{self.__energia}")
                danio = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                return danio
            else:
                self.__energia += 250
                print("No posees suficiente energia")
                print("Energia recargada, pero te atacan!")
                self.mostrar_info()
                return 0

        def cañon_de_mano(self, objetivo):   
            costo_de_energia = 250
            if self.__energia >= costo_de_energia:
                self.__energia -= costo_de_energia
                print(f"Tiro especial! ATK:{self.get_ataque_especial()}, te queda: {self.__energia}")
                danio = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio   
            else:
                self.__energia += 250
                print("No posees suficiente energia")
                print("Energia recargada, pero te atacan!")
                self.mostrar_info()
                return 0

        def canion_especial_finale(self, objetivo):   
            costo_de_energia = 1000
            if self.__energia >= costo_de_energia and self.__tiempo_ataque_finale == 0:  
                self.__energia -= costo_de_energia
                self.__ataque_finale = 100000
                self.__tiempo_ataque_finale = 5   
                print(f"Tiro de la Muerte! Te queda: {self.__energia} ptos de energia")
                danio = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio
            else:
                self.__energia += 250
                self.__cooldown = 3  
                print("No posees suficiente energia")
                print("Se te recargara la energia, pero te atacan")
                self.mostrar_info()
                return 0

        def carga_de_caballeria(self, objetivo, casillas_movidas):
            if casillas_movidas >= 2:
                danio_extra = self.get_ataque_basico() * 1.5
                print(f"¡Carga de caballeria! danio extra por moverte {casillas_movidas} casillas")
                danio = objetivo.defenderse_recibir_danio(danio_extra)
            else:
                print("No te moviste lo suficiente, ataque normal")
                danio = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
            return danio

# ============================================================
# Mago
# ============================================================
    class Mago(FichaBase):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , magia, ultimate, turnos_restantes_ataque_especial, turnos_restantes_ataque_finale, cooldown,cantidad_de_bola_fuego,cantidad_de_carambano,cantidad_de_castigo,ataque_aliado=1):
            super(). __init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial)
            self.__magia                            = magia
            self.__turnos_ataque_finale             = turnos_restantes_ataque_finale
            self.__cooldown                         = cooldown
            self.__cantidad_de_fuego                == 10
            self.__cantidad_de_carambano            == 10
            self.__cantidad_de_castigo              == 10

        def ataque_basico(self):
            costo_de_magia = 100
            if self.__magia >= costo_de_magia:
                self.__magia -= costo_de_magia
                print(f"Hechizo de destruccion: Ragnarok! ATK:{self.get_ataque_basico()}, Magia restante:{self.__magia}")
                danio_ataque_basico = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                return danio_ataque_basico
            else:
                self.__magia += 250
                print("No posees suficiente magia")
                print("Magia recargada, pero te atacan!")
                self.mostrar_info()
                return 0

        def bola_fuego_mejorada(self):
            costo_de_magia = 200
            if self.__magia >= costo_de_magia and self.__cantidad_de_fuego>0:
                self.__magia -= costo_de_magia
                print(f"Hechizo de Fuego: Bola de Fuergo Mejorada! ATK:{self.get_ataque_basico()}, Magia restante:{self.__magia}")
                danio_ataque_basico = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                return danio_ataque_basico
            else:
                self.__magia += 250
                self.__cantidad_de_bola_fuego -=1
                print("No posees suficiente magia")
                print("Magia recargada, pero te atacan!")
                self.mostrar_info()
                return 0
        
        def ataque_hielo_infernal(self):
            costo_de_magia = 100
            if self.__magia >= costo_de_magia and cantidad_de_carambano>0:
                self.__magia -= costo_de_magia
                print(f"Hechizo de Hielo:Frio Mortal de los Miel Avernos! ATK:{self.get_ataque_basico()}, Magia restante:{self.__magia}")
                danio_ataque_basico = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                return danio_ataque_basico
            else:
                self.__magia += 250
                self.__cantidad_de_carambano -=1
                print("No posees suficiente magia")
                print("Magia recargada, pero te atacan!")
                self.mostrar_info()
                return 0

        def ataque_castigo_divino(self):
            costo_de_magia = 300
            if self.__magia >= costo_de_magia and self.cantidad_de_castigo>0:
                self.__magia -= costo_de_magia
                print(f"Hechizo de Castigo Divino:Seizure! ATK:{self.get_ataque_basico()}, Magia restante:{self.__magia}")
                danio_ataque_basico = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                return danio_ataque_basico
            else:
                self.__magia += 250
                self.__cantidad_de_castigo -=1
                print("No posees suficiente magia")
                print("Magia recargada, pero te atacan!")
                self.mostrar_info()
                return 0    
        def vientos_infernales_prohibidos(self):
            costo_de_magia = 500
            if self.__magia >= costo_de_magia and self.__cooldown == 0:
                self.__magia -= costo_de_magia
                self.__cooldown = 3
                print(f"Hechizo especial prohibido: Waldgose! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia}")
                danio_ataque_especial = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio_ataque_especial
            else:
                self.__magia += 250
                self.__cooldown = 3
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero te atacan")
                self.mostrar_info()
                return 0
        def ataque_magico_prohibido_alto_rango_corte_dimensional_prohibido(self):
            costo_de_magia = 1000
            if self.__magia >= costo_de_magia and self.__cooldown ==0:
                self.__magia -= costo_de_magia
                self.__ataque_finale = 100000
                self.__cooldown = 10
                print(f"Hechizo especial prohibido de los Antiguos:Waldgose! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia}")
                danio_ataque_especial = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio_ataque_especial
            else:
                self.__magia += 250
                self.__cooldown = 3
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero te atacan")
                self.mostrar_info()
                return 0
        
        def proteccion_magica(self):
            if self.__magia>=290 and self.__cooldown == 0:
                self.__magia -=290
                self.__cooldown ==2
                print('Tu defensa aumenta segun la cantidad de magia que poseas')
                self.set_defensa(self.get_defensa()*self.__magia())
                print('El mago usa su hechizo defensivo:Escudo Magico')
                return self.get_defensa()
            else:
                self.__magia += 250
                self.__cooldown = 3
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero te atacan")
                self.mostrar_info()
                return 0
                
        def curacion_magica(self, objetivo):
            self.__vida_max = 400
            curacion = 300
            costo_de_magia = 290
            if self.get_vida() < self.__vida_max and self.__magia >= costo_de_magia and self.__cooldown == 0:
                self.__magia -= costo_de_magia
                self.__cooldown = 3
                self.set_vida(min(self.get_vida() + curacion, self.__vida_max))
                print(f"Hechizo de alto rango: Heilung! Ha restaurado {curacion} HP, vida actual {self.get_vida()} HP")
                return self.get_vida()
            else:
                self.__magia += 250
                self.__cooldown = 3
                print(f"El Archimago NO ha podido restaurar sus HP, te atacan!")
                self.mostrar_info()
                return 0
            
        def recuperar_magia(self, cantidad_de_magia):
            if self.__magia >= 1000 and self.__cooldown == 0:
                self.__magia += 0
                print('YA TENES SUFICIENTE MAGIA!')
                return True
            else:
                if self.__magia + cantidad_de_magia <= 1000 and self.__cooldown == 0:
                    self.__cooldown = 2
                    self.__magia += cantidad_de_magia
                    self.__cantidad_de_fuego      +=10
                    self.__cantidad_de_carambano  +=10
                    self.__cantidad_de_castigo    +=10
                    print(f"Hechizo prohibido, recuperacion de magia: Wiederherstellungszauber! Magia:{self.__magia}")
                    self.mostrar_info()
                    return True
                else:
                    print('No se pudo recuperar magia')
                    self.__cooldown = 2
                    self.mostrar_info()
                    return False

        def magia_de_vuelo(self, x, y):
            if self.__magia >= 150 and self.__cooldown == 0:
                self.__cooldown = 2
                self.__magia -= 150
                self.set_puntos_mov(self.get_puntos_mov() - 2)
                print(f"El Mago usa Magia de vuelo! Magia restante:{self.__magia}")
                return True
            else:
                self.__magia +=100
                print('NO tenes suficiente magia! No podes volar!')
                self.__cooldown = 2
                self.mostrar_info()
                return False

# ============================================================
# Guerrero 
# ============================================================
    class guerrero(FichaBase):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial, carga, formacion_defensiva, resistencia_fisica, resistencia_magica):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial)
            self.__danio = danio
            self.__carga = carga
            self.__formacion_defensiva = formacion_defensiva
            self.__resistencia_fisica = resistencia_fisica
            self.__resistencia_magica = resistencia_magica

        def mostrar_estadisticas(self):
            print(f"Vida: {self.get_vida()}")
            print(f"Ataque: {self.get_ataque_basico()}")
            print(f"Defensa: {self.get_defensa()}")
            print(f"Movimientos: {self.get_puntos_mov()}")
            print(f"Rango: {self.get_rango()}")
            print(f"Carga: {self.__carga}")
            print(f"Formacion defensiva: {self.__formacion_defensiva}")
            print(f"Resistencia fisica: {self.__resistencia_fisica}%")
            print(f"Resistencia magica: {self.__resistencia_magica}%")

        def ataque_basico(self, objetivo):
            danio_base = self.get_ataque_basico() - self.get_defensa()
            danio_diferencial = danio_base + self.diferencia_de_danio()
            danio_critico = self.chance_de_critico()
            danio_total = float(danio_diferencial + danio_critico)
            print(f"¡Ataque basico! Hizo {danio_total} de danio")
            danio_final = objetivo.defenderse_recibir_danio(danio_total)
            return danio_final

        def testudo(self):
            nueva_defensa = self.get_defensa() * 2
            self.set_defensa(nueva_defensa)
            print(f"¡Formacion defensiva! Defensa aumentada a {self.get_defensa()}")
            return self.get_defensa()

        def arremeter(self, objetivo, distancia):
            if distancia >= 2:
                danio_carga = self.get_ataque_basico() * distancia
                print(f"¡Arremetida! Danio por carga: {danio_carga}")
                danio_final = objetivo.defenderse_recibir_danio(danio_carga)
                return danio_final
            else:
                print("No hay suficiente distancia para arremeter")
                return self.ataque_basico(objetivo)

        def diferencia_de_danio(self):
            variable_de_danio = random.randfloat(-20, 20)
            danio_extra = self.__danio * (variable_de_danio / 100)
            nuevo_danio = round(self.__danio + danio_extra)
            return nuevo_danio

        def chance_de_critico(self):
            if random.randfloat(1, 100) <= 10:
                danio_critico = self.__danio * 2.5
                print(f"¡DANIO CRITICO! Se sufre {danio_critico}")
                return danio_critico
            else:
                return 0

        def get_carga(self):
            return self.__carga

        def get_formacion_defensiva(self):
            return self.__formacion_defensiva

        def get_resistencia_fisica(self):
            return self.__resistencia_fisica

        def get_resistencia_magica(self):
            return self.__resistencia_magica
# ==============================================================================================================
# Arquero
# ==============================================================================================================
    class Arquero(FichaBase):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial, carcaj, flecha_trucada, cooldown):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial)
            self.__carcaj = carcaj
            self.__flecha_trucada = flecha_trucada
            self.__cooldown = cooldown

        def disparar_flechas(self, objetivo):
            if self.__carcaj>=1:
                self.__carcaj -=1
                self.__flecha_trucada -= 1
                distancia_x = abs(self.get_x() - objetivo.get_x())
                distancia_y = abs(self.get_y() - objetivo.get_y())
                if distancia_x <= self.get_rango() and distancia_y <= self.get_rango():
                    danio = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                    print(f"Flecha disparada. ATQ: {self.get_ataque_basico()}, Flechas restantes: {self.__carcaj}")
                    return danio
                else:
                    print(f"¡Fallaste! El objetivo esta fuera de rango. Flechas restantes: {self.__carcaj}")
                    return 0
            else:
                print("¡Te quedaste sin flechas!")
                return 0

    
        def flechita_especial(self, objetivo):
            if self.__flecha_trucada >= 1 and carcaj>=1:
                self.__carcaj -=1
                self.__flecha_trucada -= 1
                distancia_x = abs(self.get_x() - objetivo.get_x())
                distancia_y = abs(self.get_y() - objetivo.get_y())
                if distancia_x <= self.get_rango() and distancia_y <= self.get_rango():
                    danio_base = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                    danio_fuego = danio_base * 1.5
                    print(f"¡Flecha de fuego disparada! Daño: {danio_fuego}, Flechas trucadas restantes: {self.__flecha_trucada}")
                    return danio_fuego
                else:
                    print(f"¡Fallaste! Flechas trucadas restantes: {self.__flecha_trucada}")
                    return 0
            else:
                print("Ya no tenes flechas especiales")
                return 0

        def recarga_rapida(self):
            if self.__carcaj <= 5 or self.__flecha_trucada <= 4 and self.__cooldown == 0:
                self.__cooldown = 2
                self.__carcaj = 30
                self.__flecha_trucada = 10
                print('¡Recarga rapida! Flechas restauradas')
                print(f"Flechas: {self.__carcaj}, Flechas trucadas: {self.__flecha_trucada}")
                return True
            else:
                print("No necesitas recargar o esta en cooldown")
                return False

        
        def flecha_de_hielo(self, objetivo):
                if self.__flecha_trucada >= 1 and carcaj>=1:
                    self.__carcaj -=1
                    self.__flecha_trucada -= 1
                if distancia_x <= self.get_rango() and distancia_y <= self.get_rango():
                    danio_base = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                    danio_hielo = danio_base * 2.0
                    print(f"¡Flecha de hielo disparada! Daño: {danio_fuego}, Flechas trucadas restantes: {self.__flecha_trucada}")
                    return danio_hielo
                else:
                    print(f"¡Fallaste! Flechas trucadas restantes: {self.__flecha_trucada}")
                    return 0
            else:
                print("Ya no tenes flechas especiales")
                return 0
        def flecha_venenosa(self,objetivo):
                if self.__flecha_trucada >= 1 and carcaj>=1:
                self.__carcaj -=1
                self.__flecha_trucada -= 1
                distancia_x = abs(self.get_x() - objetivo.get_x())
                distancia_y = abs(self.get_y() - objetivo.get_y())
                if distancia_x <= self.get_rango() and distancia_y <= self.get_rango():
                    danio_base = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                    danio_venenosa = danio_base * 3.0
                    print(f"¡Flecha venenosa disparada! Daño: {danio_venenosa}, Flechas trucadas restantes: {self.__flecha_trucada}")
                    return danio_venenosa
                else:
                    print(f"¡Fallaste! Flechas trucadas restantes: {self.__flecha_trucada}")
                    return 0
            else:
                print("Ya no tenes flechas especiales")
                return 0
        def flecha_explosiva(self,objetivo):
                if self.__flecha_trucada >= 1 and carcaj>=1:
                self.__carcaj -=1
                self.__flecha_trucada -= 1
                distancia_x = abs(self.get_x() - objetivo.get_x())
                distancia_y = abs(self.get_y() - objetivo.get_y())
                if distancia_x <= self.get_rango() and distancia_y <= self.get_rango():
                    danio_base = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                    danio_explosiva = danio_base * 10.5
                    print(f"¡Flecha de fuego disparada! Daño: {danio_explosiva}, Flechas trucadas restantes: {self.__flecha_trucada}")
                    return danio_explosiva
                else:
                    print(f"¡Fallaste! Flechas trucadas restantes: {self.__flecha_trucada}")
                    return 0
            else:
                print("Ya no tenes flechas especiales")
                return 0
        def flecha_sombria(self,objetivo):
            if self.__flecha_trucada >= 1 and carcaj>=1:
                self.__flecha_trucada -= 1
                distancia_x = abs(self.get_x() - objetivo.get_x())
                distancia_y = abs(self.get_y() - objetivo.get_y())
                if distancia_x <= self.get_rango() and distancia_y <= self.get_rango():
                    danio_base = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                    danio_sombria= danio_base * 30.0
                    print(f"¡Flecha sombria disparada! Daño: {danio_sombria}, Flechas trucadas restantes: {self.__flecha_trucada}")
                    return danio_explosiva
                else:
                    print(f"¡Fallaste! Flechas trucadas restantes: {self.__flecha_trucada}")
                    return 0
            else:
                print("Ya no tenes flechas especiales")
                return 0
            
        def tiro_doble(self,objetivo):
            if self.__flecha_trucada >= 1 and carcaj>=1:
                self.__carcaj -=2
                self.__flecha_trucada -= 2
                distancia_x = abs(self.get_x() - objetivo.get_x())
                distancia_y = abs(self.get_y() - objetivo.get_y())

                if distancia_x <= self.get_rango() and distancia_y <= self.get_rango():

                    danio1 = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                    print(f"¡Primer disparo! Daño: {danio1}, Carcaj:{sel.__carcaj} , Flechas trucadas restantes: {self.__flecha_trucada}")
                    
                    danio2 = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                    print(f"¡Segundo disparo! Daño: {danio1}, Carcaj:{sel.__carcaj} , Flechas trucadas restantes: {self.__flecha_trucada}")
                    danio_total = danio1 + danio2             
                    return danio_total
                else:
                    print(f"¡Fallaste! Carcaj :{self.__carcaj}, Flechas trucadas restantes: {self.__flecha_trucada}")
                    return 0
            else:
                print("Ya no tenes flechas especiales")
                return 0

        def flecha_electrica(self,objetivo):
            if self.__flecha_trucada >= 1 and carcaj>=1:
                self.__carcaj -=1
                self.__flecha_trucada -= 1
                distancia_x = abs(self.get_x() - objetivo.get_x())
                distancia_y = abs(self.get_y() - objetivo.get_y())
                if distancia_x <= self.get_rango() and distancia_y <= self.get_rango():
                    danio_base = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                    danio_electrica = danio_base * 25.0
                    print(f"¡Flecha electrica disparada! Daño: {danio_electrica}, Flechas trucadas restantes: {self.__flecha_trucada}")
                    return danio_electrica
                else:
                    print(f"¡Fallaste! Flechas trucadas restantes: {self.__flecha_trucada}")
                    return 0
            else:
                print("Ya no tenes flechas especiales")
                return 0

# ============================================================
# Lich
# ============================================================
    class Lich(FichaBase):
        # ERROR: __init__ con tres guiones; super().__init__ mal escrito
        def __init__(self, clase, vida, ataque, defensa,punto_mov, rango, danio, magia, x, y):
            super(). __init__(clase,vida,ataque,defensa,punto_mov,rango,danio,x,y)
            self.__magia = magia
    
        def ataque_a_enemigo(self):
            ataque_e=80
            print("danio convertivo al Mago de fede:", ataque_e)
            return ataque_e

        def defensa(self,ataque_e):
            prota.vida = prota.vida - (ataque_e // 2)
            print(f"Te defendiste. Recibiste {ataque_e // 2} de danio. HP actual: {self.__vida}")
            return prota.vida    

        def pocion_de_vida(self):
            vida=random.randfloat(20,90)
            self.__vida += vida
            print("el lich se esta papoteando")

        def levantar_muertos(self):
            if self.__punto_mov >= 5:
                # ERROR: floatenta instanciar guerrero sin argumentos requeridos
                guerrero(self.__x+1,self.__y-1)
            else: print("insuficiente mana")

        def drenar_vida(self):
            if self.__punto_mov >= 5:
                # ERROR: self.__atacar no existe
                danio=self.__atacar+self.__magia
                self.__vida+=danio
                print("El lich a usado el chupamatracas")
                return(danio)

        def aura_mortal(self):
            print(f"el lich emite su aura magica mortal")
            # ERROR: self.__ataque() es un metodo inexistente; debe ser get_ataque()
            return self.__magia*0.15+self.__ataque()

        def ataque_basico(self):
            print(f"Orbe de sombras! Los puntos de ataque son: {self.__ataque}")
            return self.__ataque
# ============================================================
# Clerigo
# ============================================================
    class Clerigo(FichaBase):
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, ,magia, ataque_finale, turnos_restantes_ataque_especial, turnos_restantes_ataque_finale, cooldown, ataque_aliado=1):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial)
            self.__ataque_finale = ataque_finale
            self.__magia = magia
            self.__vida_max = vida_max
            self.__turnos_ataque_finale = turnos_restantes_ataque_finale
            self.__cooldown = cooldown

        def sanación_grupal(self, aliados):
            if self.__magia >= 200 and self.__cooldown ==0
                self:__magia -=200
                self.__cooldown = 2
                distancia_x = abs(self.get_x() - aliado.get_x())
                distancia_y = abs(self.get_y() - aliado.get_y())
                if distancia_x <= 2 and distancia_y <= 2:
                    nueva_vida = aliado.get_vida() * 0.50
                    aliado.set_vida(nueva_vida)              
                    print(f"¡Bendicion Santuc! Los aliados {aliado.get_clase()} recuperan HP. HP actuales: {nueva_vida}")
                    return nueva_vida
                else:
                    print(f"{aliado.get_clase()} estan demasiado lejos")
                    return aliado.get_vida() * 0.05

        def luz_cegadora_dia(self, enemigos):
            if self.__magia >=300 and self.__cooldown==0:
                self:__magia -=300
                self.__cooldown = 3
                enemigos_oscuros = ['No muerto','Lich', 'Genio Malvado', 'Demonio', 'Señor Oscuro']
                if enemigo.get_clase() in enemigos_oscuros:
                    danio_base = enemigo.defenderse_recibir_danio(self.get_ataque_especial())
                    danio_sagrado = danio_base * 3.5
                    print('Hechizo divino:Dia!')
                    return danio_sagrado
                else:
                    if not enemigo.get_clase() in enemigos_oscuros:
                        danio_base = enemigo.defenderse_recibir_danio(self.get_ataque_especial())
                        print('EXORCISMO SAGRADO!')
                        return danio_base

        def exorcismo(self, enemigo):
            if self.__magia >=400 and self.__cooldown==0:
                self:__magia -=400
                self.__cooldown = 5
                enemigos_oscuros = ['No muerto,Lich,Genio Malvado, Demonio, Señor Oscuro']
                if enemigo.get_clase() in enemigos_oscuros:
                    danio_base = enemigo.defenderse_recibir_danio(self.get_ataque_especial())
                    danio_sagrado = danio_base * 4.5
                    print('EXORCISMO SAGRADO!')
                    return danio_sagrado
                else:
                    if not enemigo.get_clase() in enemigos_oscuros:
                        danio_base = enemigo.defenderse_recibir_danio(self.get_ataque_especial())
                        print('EXORCISMO SAGRADO!')
                        return danio_base

        def palabras_de_fe(self, objetivo):
            if self.__magia >=100 and self.__cooldown==0:
                self:__magia -=100
                self.__cooldown = 3
                enemigos_oscuros = ['No muerto,Lich,Genio Malvado, Demonio, Señor Oscuro']
                if enemigo.get_clase() in enemigos_oscuros:
                    ataque_actual_enemigo = objetivo.get_ataque()
                    nuevo_ataque_enemigo  = ataque_actual_enemigo * 0.90
                    nerffeo_enemigo = objetivo.set_ataque(nuevo_ataque_enemigo)
                    print('El clerigo uso sus poderes, maldijo al enemigo reduciendo el ataque del mismo')
                else:
                    ataque_actual_enemigo = objetivo.get_ataque()
                    nuevo_ataque_enemigo  = ataque_actual_enemigo * 0.40
                    nerffeo_enemigo = objetivo.set_ataque(nuevo_ataque_enemigo)
                    print('El clerigo uso sus poderes, maldijo al enemigo reduciendo el ataque del mismo')
            else:
                self.__magia +=100
                print(No posees suficiente magia!)
                return 0
        def escudo_de_fe_magico(self):
            if self.__magia >=200 and self.__cooldown == 0:
                self.set_defensa(self.get_defensa() + 1000)
                print('El clerigo uso sus dones y poderes para protegerse con un escudo!')
                self.get_defensa()
            else:
                            else:
                self.__magia +=100
                print(No posees suficiente magia!)
                return 0
        def mi_fe_es_inquebrantable(self):
            self.__ataque_finale = 10000
            costo_de_magia = 1000
            if self.__magia >= costo_de_magia and self.__turnos_ataque_finale == 0:
                self.set_vida(self.get()*0.5)
                self.__magia -= costo_de_magia
                self.__turnos_ataque_finale = 10
                print(f"Hechizo de Fe Final:Artema Ultima! {self.__ataque_finale}, le quedan {self.__magia} ptos de magia")
                danio_ataque_finale = objetivo.defenderse_recibir_danio(self.__ataque_finale)
                print('El hechizo de fe final dejo agotado al clerigo, se le redujo a la mitad la vida')
                return danio_ataque_finale
            else:
                self.__magia += 250
                self.__turnos_ataque_finale = 10
                self.mostrar_info()
                return 0

# ============================================================
# ArchiMago
# ============================================================
    class ArchiMago(FichaBase):

        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , vida_max, magia, ultimate, turnos_restantes_ataque_especial, turnos_restantes_ataque_finale, cooldown, ataque_aliado=1):
            super().__init__(clase, vida, ataque, defensa, punto_mov, rango, danio, x, y, , ataque_aliado, turnos_restantes_ataque_especial)
            self.__ultimate = ultimate
            self.__magia = magia
            self.__vida_max = vida_max
            self.__turnos_ataque_finale = turnos_restantes_ataque_finale
            self.__cooldown = cooldown

        def ataque_basico(self, objetivo):
            costo_de_magia = 100
            if self.__magia >= costo_de_magia:
                self.__magia -= costo_de_magia
                print(f"Hechizo de Fuego: Vollzanbel! ATK:{self.get_ataque_basico()}, Magia restante:{self.__magia}")
                danio_ataque_basico = objetivo.defenderse_recibir_danio(self.get_ataque_basico())
                return danio_ataque_basico
            else:
                self.__magia += 250
                print("No posees suficiente magia")
                print("Magia recargada, pero te atacan!")
                self.mostrar_info()
                return 0
        
        def curacion_magica(self, objetivo):
            self.__vida_max = 400
            curacion = 300
            costo_de_magia = 290
            if self.get_vida() < self.__vida_max and self.__magia >= costo_de_magia and self.__cooldown == 0:
                self.__magia -= costo_de_magia
                self.__cooldown = 3
                self.set_vida(min(self.get_vida() + curacion, self.__vida_max))
                print(f"Hechizo de alto rango: Heilung! Ha restaurado {curacion} HP, vida actual {self.get_vida()} HP")
                return self.get_vida()
            else:
                self.__magia += 250
                self.__cooldown = 3
                print(f"El Archimago NO ha podido restaurar sus HP, te atacan!")
                self.mostrar_info()
                return 0
            
        def recuperar_magia(self, cantidad_de_magia):
            if self.__magia >= 1000 and self.__cooldown == 0:
                self.__magia += 0
                print('YA TENES SUFICIENTE MAGIA!')
                return True
            else:
                if self.__magia + cantidad_de_magia <= 1000 and self.__cooldown == 0:
                    self.__cooldown = 2
                    self.__magia += cantidad_de_magia
                    print(f"Hechizo prohibido, recuperacion de magia: Wiederherstellungszauber! Magia:{self.__magia}")
                    return True
                else:
                    print('No se pudo recuperar magia')
                    self.__cooldown = 2
                    self.mostrar_info()
                    return False

        def magia_de_vuelo(self, x, y):
            if self.__magia >= 200 and self.__cooldown == 0:
                self.__cooldown = 2
                self.__magia -= 150
                self.set_puntos_mov(self.get_puntos_mov() - 2)
                print(f"El Archimago usa Magia de vuelo! Magia restante:{self.__magia}")
                return True
            else:
                print('NO tenes suficiente magia! No podes volar!')
                self.__cooldown = 2
                self.mostrar_info()
                return False

        def ataque_especial(self, objetivo):
            costo_de_magia = 300
            if self.__magia >= costo_de_magia and self.__cooldown == 0:
                self.__magia -= costo_de_magia
                self.__cooldown = 2
                print(f"Hechizo especial prohibido: Doom! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia}")
                danio_ataque_especial = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio_ataque_especial
            else:
                self.__magia += 250
                self.__cooldown = 2
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero te atacan")
                self.mostrar_info()
                return 0

        def ataque_gelido(self, objetivo):
            costo_de_magia = 259
            if self.__magia >= costo_de_magia and self.__cooldown == 0:
                self.__magia -= costo_de_magia
                self.__cooldown = 2
                print(f"Hechizo especial prohibido: Tödlicher Wfloater! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia}")
                danio_ataque_especial = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio_ataque_especial
            else:
                self.__magia += 250
                self.__cooldown = 2
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero te atacan")
                self.mostrar_info()
                return 0

        def ataque_oscuro(self, objetivo):
            costo_de_magia = 360
            if self.__magia >= costo_de_magia and self.__cooldown == 0:
                self.__magia -= costo_de_magia
                self.__cooldown = 2
                print(f"Hechizo especial prohibido: Ewige Finsternis! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia}")
                danio_ataque_especial = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio_ataque_especial
            else:
                self.__magia += 250
                self.__cooldown = 2
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero te atacan")
                self.mostrar_info()
                return 0

        def ataque_espadas_magicas_de_luz(self, objetivo):
            costo_de_magia = 500
            if self.__magia >= costo_de_magia and self.__cooldown == 0:
                self.__magia -= costo_de_magia
                self.__cooldown = 3
                print(f"Hechizo especial prohibido:: Catastravia! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia}")
                danio_ataque_especial = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio_ataque_especial
            else:
                self.__magia += 250
                self.__cooldown = 3
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero te atacan")
                self.mostrar_info()
                return 0

        def ataque_magico_relampago(self, objetivo):
            costo_de_magia = 365
            if self.__magia >= costo_de_magia and self.__cooldown == 0:
                self.__magia -= costo_de_magia
                self.__cooldown = 2
                print(f"Hechizo especial prohibido: Judradjim! Tu hechizo usa magia muy poderosa, te quedan :{self.__magia}")
                danio_ataque_especial = objetivo.defenderse_recibir_danio(self.get_ataque_especial())
                return danio_ataque_especial
            else:
                self.__magia += 250
                self.__cooldown = 2
                print("No posees suficiente magia")
                print("Se te recargara la magia, pero te atacan")
                self.mostrar_info()
                return 0
        
        def ataque_finale(self, objetivo):
            self.__ultimate = 10000000
            costo_de_magia = 1000
            if self.__magia >= costo_de_magia and self.__turnos_ataque_finale == 0:
                self.__magia -= costo_de_magia
                self.__turnos_ataque_finale = 10
                print(f"Hechizo Final: ULTIMATE ZOOLTRAAK! {self.__ultimate}, le quedan {self.__magia} ptos de magia")
                danio_ataque_finale = objetivo.defenderse_recibir_danio(self.__ultimate)
                return danio_ataque_finale
            else:
                self.__magia += 250
                self.__turnos_ataque_finale = 10
                self.mostrar_info()
                return 0
            
        def sabiaduria_ancestral(self):
            self.__magia += 300
            return self.__magia #ayuda, no se me ocurre como mejorarlo mas

        def detener_el_tiempo(self):
            costo_de_magia = 800
            if self.__magia >=costo_de_magia and self.__cooldown ==0:
                self.__magia -= costo_de_magia
                self.__cooldown = 5
                self.set_vida(self.get_vida()-200)
                print(' DETENER EL TIEMPO!')
                print( 'El Archimago uso su hechizo prohibido del grimorio de los Antiguos:Vialathor, al usarlo pierde mucha magia y una porcion de vida')
                self.mostrar_info()
                return True
            else:
                print('Oh no, FALLASTE! Tu Archimago pierde vida')
                self.__cooldown = 5
                self.set_vida(self.get_vida()-250)
                self.mostrar_info()
                return False
        # ============ CLON ILUSIONARIO ============
        def ilusion_de_archimago(self,x,y):
            costo_de_magia =390
            if self.__magia >=390 and self.__cooldown == 0:
                self.__magia -=390
                self.__cooldown =3
                print('El Archimago usa un hechizo oscuro de su grimorio maldito: Einfach!')
                print('Un clon de sombras aparece por dos turnos')
                return True
            else:
                self.__magia +=150
                print('Oh no Fallaste!')
                return False



# ============================================================
# === IA del Dragon ===
# ============================================================
    class ia_del_dragon:
        def __init__(self):
            pass
        
        # ERROR: el parametro 'vida' no se usa; llama a objeto.defenderse() que no existe
        def evalua_situacion_vida(self, objeto, enemigo,vida):
                """El Dragon decide si defenderse o atacar"""
                if objeto.get_vida() < 50: print("El dragon se defiende!")
                objeto.defenderse()

        # ERROR: get__espinas no existe (doble guion mal escrito)
        def evalua_ataque_con_espinas(self,objetivo):
            if objetivo.get__espinas()<50:
                print("resive las espinas maldito ninfomano")
            
        # ERROR: get__magia no existe; recuperar__magia tampoco
        def evalua_situacion_magia(self, objeto):
            """El Dragon decide si usar magia o recuperarla"""
            if objeto.get__magia() < 20: print("El dragon recupera magia!")    
            objeto.recuperar__magia()
        
        # ERROR: recursión infinita (tomar_desicion_de_ataque se llama a sí misma sin condición de parada)
        def tomar_desicion_de_ataque(self,objetivo):
            print ("estoy pensando como destrozarte")
            self.__evalua_ataque_con_espinas(objetivo)
            self.__evalua_situacion_magia(objetivo)
            self.__tomar_desicion_de_ataque(objetivo)
            self.__evalua_situacion_vida(objetivo.get_vida())

# ============================================================
# === IA Base ArchiMago ===
# ============================================================
    class IA_Base_ArchiMago:
        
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
            # ERROR: objeto.__magia acceso a privado desde fuera (no debería)
            if objeto.__magia in range(800,1001):
                if random.randfloat(1,6) ==1:
                    # ERROR: llama a ataque_finale y ataque_especial sin pasar parametros correctos;
                    # ademas usa defenderse_recibir_danio() sin argumento
                    objeto.ataque_finale(enemigo.defenderse_recibir_danio())or objeto.ataque_especial(enemigo.defenderse_recibir_danio())
                elif random.randfloat(1,6) == 2:
                    objeto.ataque_espadas_magicas_de_luz(enemigo.defenderse_recibir_danio()) or objeto.ataque_oscuro(enemigo.defenderse_recibir_danio())
                elif random.randfloat(1,6) == 3:
                    objeto.ataque_gelido(enemigo.defenderse_recibir_danio()) or objeto.ataque_oscuridad(enemigo.defenderse_recibir_danio()) # ERROR: ataque_oscuridad no existe
                elif random.randfloat(1,6) == 4:
                    objeto.ataque_gelido(enemigo.defenderse_recibir_danio()) or objeto.ataque_oscuridad(enemigo.defenderse_recibir_danio())
                elif random.randfloat(1,6) == 5:
                    objeto.ataque_basico(enemigo.defenderse_recibir_danio()) or objeto.ataque_especial(enemigo.defenderse_recibir_danio())
                    
        def evaluar_situacion_vida(self,objeto,enemigo):
            if objeto.vida <150 and objeto.__magia <500:
                # ERROR: ataque_especial sin argumento
                objeto.ataque_especial()
            else:
                # ERROR: falta 'self.__' para llamar a evalua_situacion_magia
                evalua_situacion_magia(objeto,enemigo)
                objeto.ataque_basico()
                        
# ============================================================
# === IA Guerrero ===
# ============================================================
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

# ============================================================
# === IA General ===
# ============================================================
    class Ia_General(FichaBase):
        # ERROR: hereda de FichaBase pero no llama a super().__init__ y no define atributos
        def __init__(self):
            pass

        def attack(self):
            # ERROR: usa variable local 'ataque' sin definir; debe ser self.__get_ataque()
            ataque=ataque+self.__get_ataque()
            return ataque

        def potenciador_general(self,unidades_ia):
            for unidad in unidades_ia:
                # ERROR: get_x y get_y no son metodos, faltan parentesis
                if unidad.get_x in rango_x and unidad.get_y in rango_y:
                    rango_x = -3>= self.__get_x and self.__get_x <=3
                    rango_y = -3>= self.__get_y and self.__get_y <=3
                    # ERROR: set_buff no existe; retorna comparación en vez de asignación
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
                    # ERROR: unidad.attack() no existe
                    if unidad.attack()==True:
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
            # ERROR: set_x no es un metodo, debe ser self.__x = x
            self.__set_x = x
            self.__set_y = y

        def recibir_potenciador(self):
            # ERROR: self.__ataque_aliado no existe
            self.__ataque = self.__ataque_aliado * self.__ataque
            return self.__ataque

# ============================================================
# FUNCIONES Y SCREEN (sin cambios)
# ============================================================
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
            if (unidad. and unidad.x == store.jugador_x and unidad.y == store.jugador_y):
                renpy.notify("Encontraste un " + unidad.clase)
        return movio

label start:
    pass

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















# ============================================================
# MEJORAS Y NUEVOS MeTODOS PARA CADA CLASE
# ============================================================

# ------------------------------------------------------------
# Mago
# ------------------------------------------------------------
#   def bola_fuego_mejorada(self, objetivo):
#       """Bola de fuego con area: danio al objetivo y mitad a enemigos adyacentes."""
#
#   def tormenta_de_hielo(self, enemigos):
#       """Congela a todos los enemigos en rango, reduciendo su movimiento a 0 por 1 turno."""
#
#   def escudo_arcano(self):
#       """Aumenta la defensa magica del mago durante 2 turnos."""
#
#   def teleportarse(self, x, y):
#       """El mago se teletransporta a una casilla dentro del rango de visión."""
#
#   def rafaga_de_viento(self, objetivo):
#       """Empuja al objetivo una casilla hacia atras y le hace danio leve."""
#
#   def meditar(self):
#       """Recupera el doble de magia durante un turno pero no puede actuar."""

# ------------------------------------------------------------
# Archimago
# ------------------------------------------------------------
#   def tormenta_de_mana(self):
#       """Drena 50 de magia a todos los enemigos y la transfiere al archimago."""
#
#   def meteorito(self, x, y):
#       """Invoca un meteorito que daña en area 3x3 con danio masivo."""
#
#   def cadena_de_relampagos(self, objetivo_principal):
#       """Rayo que salta a hasta 3 enemigos cercanos al objetivo inicial."""
#
#   def detener_el_tiempo(self):
#       """Salta el turno de todos los enemigos. Coste muy alto de magia."""
#
#   def clon_ilusorio(self, x, y):
#       """Crea una copia falsa del archimago que atrae ataques y desaparece en 2 turnos."""
#
#   def sabiduría_ancestral(self):
#       """Mejora permanentemente el poder magico en un 5% (usable una vez por partida)."""

# ------------------------------------------------------------
# General
# ------------------------------------------------------------
#   def grito_de_guerra(self):
#       """Aumenta el ataque de todos los aliados en rango 3 durante 2 turnos."""
#
#   def formación_cerrada(self, aliados):
#       """Otorga un escudo que absorbe 20 puntos de danio a cada aliado adyacente."""
#
#   def planificar_estrategia(self):
#       """El próximo ataque de un aliado tendra 100% de crítico. Se elige tras usar."""
#
#   def retirada_tactica(self, aliado, x, y):
#       """Mueve a un aliado herido a una casilla segura y le da defensa extra."""
#
#   def floatimidar(self, objetivo):
#       """Reduce el ataque del enemigo un 30% durante 2 turnos."""
#
#   def sacrificio_heroico(self):
#       """El general recibe todo el danio dirigido a aliados cercanos durante un turno."""

# ------------------------------------------------------------
# Dragon
# ------------------------------------------------------------
#   def vuelo(self, x, y):
#       """El dragon vuela a cualquier casilla del mapa ignorando obstaculos. Coste de magia."""
#
#   def aliento_de_fuego(self, objetivos):
#       """Línea de fuego que daña a todos los enemigos en 3 casillas en dirección recta."""
#
#   def escamas_reflectantes(self):
#       """Devuelve un 30% del danio recibido al atacante durante 2 turnos."""
#
#   def rugido_ensordecedor(self):
#       """Aturde a todos los enemigos en un radio de 2 casillas (no atacan siguiente turno)."""
#
#   def regeneración_dragon(self):
#       """Recupera un 15% de vida maxima cada turno durante 3 turnos."""
#
#   def cola_destructora(self, x, y):
#       """Barrido de cola en cono de 3 casillas con danio y empuje."""

# ------------------------------------------------------------
# Guerrero
# ------------------------------------------------------------
#   def carga_pesada(self, objetivo):
#       """Corre hacia el enemigo y ataca; si recorre al menos 2 casillas, danio extra."""
#
#   def grito_desafiante(self):
#       """Los enemigos cercanos solo pueden atacar al guerrero este turno."""
#
#   def bloqueo_escudo(self):
#       """Reduce el danio recibido en un 80% este turno, pero no puede atacar."""
#
#   def contraataque(self):
#       """Postura: si es atacado en el siguiente turno, devuelve el 50% del danio."""
#
#   def hendidura(self, objetivo):
#       """Ataque que tambien daña a enemigos adyacentes al objetivo."""
#
#   def segundo_viento(self):
#       """Recupera el 30% de la vida maxima una vez por batalla."""

# ------------------------------------------------------------
# Arquero
# ------------------------------------------------------------
#   def lluvia_de_flechas(self, area_x, area_y):
#       """Lanza flechas en una zona de 3x3, danio reducido pero a varios enemigos."""
#
#   def flecha_venenosa(self, objetivo):
#       """Aplica veneno: el enemigo pierde un 10% de vida actual cada turno por 3 turnos."""
#
#   def flecha_atadora(self, objetivo):
#       """Inmoviliza al enemigo (no puede moverse) durante 2 turnos."""
#
#   def trampa_de_cuerda(self, x, y):
#       """Coloca una trampa in que detiene al primer enemigo que pise la casilla."""
#
#   def vista_de_halcón(self):
#       """Aumenta el rango en 2 y probabilidad de crítico en 20% durante 3 turnos."""
#
#   def disparo_certero(self, objetivo):
#       """Disparo con 100% de precisión, ignora defensa y evasión."""

# ------------------------------------------------------------
# Clerigo (Curandero)
# ------------------------------------------------------------
#   def sanación_grupal(self, aliados):
#       """Cura 25 HP a todos los aliados en un radio de 2 casillas."""
#
#   def bendición_sagrada(self, aliado):
#       """El aliado gana inmunidad a estados negativos durante 2 turnos."""
#
#   def palabra_de_retorno(self, aliado):
#       """Teletransporta a un aliado caído (0 HP) de vuelta a la base, reviviendolo con 20% de vida."""
#
#   def luz_cegadora(self, enemigos):
#       """Reduce la precisión de los enemigos en area, haciendo que fallen un 30%."""
#
#   def aura_sanadora(self):
#       """Pasiva: al inicio de cada turno, cura 5 HP a todos los aliados adyacentes."""
#
#   def exorcismo(self, enemigo):
#       """danio masivo contra no-muertos (esqueletos, nigromantes, etc.)."""












# 1. SISTEMA DE TURNOS
#    - Crear una clase GestorTurnos que mantenga una cola de turnos ordenada por velocidad/iniciativa.
#    - Metodo siguiente_turno() que devuelva la unidad a la que le toca actuar.
#    - Permitir que la velocidad pueda ser modificada por habilidades o estados.
#    - Agregar un contador de "puntos de acción" por turno en lugar de solo ataque/movimiento.

# 2. MeTODOS ADICIONALES EN FichaBase
#    - Getters y setters completos: get_defensa(), get_rango(), get_x(), get_y(),
#      set_defensa(), set_ataque(), set_x(), set_y().
#    - distancia_a(otro): devuelve la distancia Manhattan (|x1-x2| + |y1-y2|) o euclidiana.
#    - esta_en_rango(otro): verifica si la distancia es <= self.__rango.
#    - puede_moverse_a(x, y): comprueba si el movimiento es valido y cuesta <= self.__punto_mov.
#    - recibir_curacion(cantidad): aumenta la vida respetando un maximo.
#    - recibir_buff(estadistica, valor): modifica temporalmente un atributo.
#    - clonar(): crea una copia de la unidad (para IA o simulaciones).
#    - obtener_info_dict(): devuelve un diccionario con todas las estadísticas para la UI.

# 3. NUEVAS CLASES DE UNIDADES
#    - Asesino: modo sigiloso (esconderse), ataque por la espalda con danio crítico, envenenar.
#    - Paladín: bendecir aliado (aumenta defensa), golpe sagrado, aura que cura por turno.
#    - Invocador: llamar criaturas que actúan como unidades independientes pero temporales.
#
# 4. SISTEMA DE ESTADOS ALTERADOS (BUFFS/DEBUFFS)
#    - Clase Estado con nombre, duración, efecto (función) y modificador.
#    - Metodos en FichaBase: aplicar_estado(estado), remover_estado(nombre), actualizar_estados().
#    - Estados sugeridos:
#        * Quemadura: danio fijo por turno.
#        * Congelación: salta un turno o reduce movimiento a 0.
#        * Veneno: danio porcentual (10% vida actual).
#        * Aturdido: no puede actuar.
#        * Bendecido: aumenta ataque/defensa temporalmente.
#        * Maldito: reduce atributos.
#        * Regeneración: recupera vida cada turno.
#    - Al final de cada turno, se reducen las duraciones y se aplican efectos.

# 5. MAPA Y TERRENO
#    - Representar el mapa con una matriz de objetos Casilla.
#    - Cada Casilla tiene tipo (normal, bosque, montaña, pantano, agua, muro) y posible objeto.
#    - Efectos: bosque da +2 defensa, pantano gasta +1 movimiento, montaña da +1 rango, agua solo vuelo.
#    - Metodo en FichaBase: obtener_bonus_terreno() que consulta el mapa.
#    - Crear un generador de mapas aleatorios con obstaculos.

# 6. floatERFAZ DE USUARIO
#    - Mostrar panel con estadísticas detalladas de la unidad seleccionada (vida, ataque, defensa, etc.).
#    - Indicador visual de estados alterados (iconos sobre la unidad).
#    - Previsualización del rango de ataque y movimiento al seleccionar una unidad.
#    - Confirmación de ataque con calculo de danio estimado.
#    - Log de batalla en pantalla con los últimos eventos.
#    - Teclas rapidas para acciones (A = atacar, M = mover, H = habilidad, E = esperar).

# 7. floatELIGENCIA ARTIFICIAL
#    - Jerarquía de decisiones: 1) curarse si vida < umbral, 2) atacar enemigo en rango mas debil,
#      3) moverse hacia cobertura, 4) usar habilidad de area si hay múltiples enemigos.
#    - Evaluación de amenaza: dar prioridad a unidades con alto ataque o que pueden curar.
#    - Kiting: mantener distancia si es unidad de rango, alejarse del enemigo mas cercano.
#    - Trabajo en equipo: si un aliado esta atacando a un objetivo, concentrar ataques en el.
#    - Uso de terreno: preferir moverse a casillas con bono defensivo.
#    - Anticipación: simular turnos futuros basicos para elegir mejor acción.

# 8. PROGRESIÓN Y EXPERIENCIA
#    - Las unidades ganan XP al infligir danio o eliminar enemigos.
#    - Niveles: al subir, aumentan atributos base y se puede elegir una mejora (ataque, defensa, vida max, nueva habilidad).
#    - arbol de talentos simple: rama ofensiva, defensiva o de soporte.
#    - Guardar el progreso de cada tipo de unidad entre partidas (desbloqueables).

# 9. INVENTARIO Y OBJETOS
#    - Clase Objeto con nombre, tipo (consumible, equipable), efecto.
#    - Inventario por unidad (lista de objetos).
#    - Metodos: usar_item(indice), equipar(objeto), desequipar(tipo).
#    - Ejemplos de objetos: poción de vida (+50 HP), bomba de humo (reduce rango enemigo), botas de velocidad (+1 mov), espada afilada (+10 ataque).
#    - Se pueden comprar objetos con oro obtenido en batallas.

# 10. MODOS DE JUEGO
#     - Campaña con historia: serie de mapas con dialogos entre misiones.
#     - Modo supervivencia: oleadas de enemigos.
#     - Multijugador local a pantalla partida o por turnos (hotseat).
#     - Multijugador en red usando el sistema de Ren'Py + Python socket.

# 11. SONIDO Y MÚSICA
#     - Efectos de sonido para cada tipo de ataque (espada, flecha, hechizo).
#     - Música dinamica que cambia cuando hay pocas unidades o jefe final.
#     - Sonido de movimiento, selección de unidad y muerte.

# 12. GUARDADO Y CARGA
#     - Serializar estado completo: unidades, mapa, turno actual, variables globales.
#     - Usar pickle (cuidado con seguridad) o JSON con funciones de reconstrucción.
#     - Opción de guardado automatico al comenzar cada turno.

# 13. SISTEMA DE COMBOS Y SINERGIAS
#     - Si un mago ataca a un enemigo mojado (por hechizo de agua), el danio de rayo se duplica.
#     - Guerrero y Curandero: si estan adyacentes, el guerrero recibe bendición automatica.
#     - Ataque combinado: dos unidades adyacentes al mismo enemigo pueden hacer un ataque conjunto con bonificación.

# 14. VARIABLES DE DIFICULTAD
#     - Ajustar estadísticas base de enemigos, cantidad y comportamiento de IA.
#     - Modo facil: menos enemigos, IA mas pasiva.
#     - Modo difícil: enemigos usan tacticas avanzadas, tienen mas vida.

# 15. OPTIMIZACIONES Y LIMPIEZA
#     - Evitar acceso a atributos privados con doble guion fuera de la clase; usar getters/setters.
#     - Documentar todos los metodos con docstrings.
#     - Separar la lógica del juego de la presentación (modelo-vista-controlador).
#     - Escribir pruebas unitarias para los metodos principales (mover, atacar, calcular danio).