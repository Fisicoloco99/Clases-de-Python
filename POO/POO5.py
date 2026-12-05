# ============================================================
# CODIGO BASE PARA JUEGO DE ESTRATEGIA POR TURNOS (RENPY)
# ============================================================

# ============================================================
# VARIABLES GLOBALES DE RENPY
# ============================================================
# Las variables con 'default' son accesibles desde cualquier parte del juego
# Se almacenan en el 'store' de Ren'Py

default jugador_x = 0  # Posicion X actual del jugador en el tablero (columna)
default jugador_y = 0  # Posicion Y actual del jugador en el tablero (fila)
default destino_x = 0  # Coordenada X a donde el jugador quiere moverse
default destino_y = 0  # Coordenada Y a donde el jugador quiere moverse


# ============================================================
# BLOQUE DE CODIGO PYTHON
# ============================================================
# Todo lo que esta dentro de 'init python:' se ejecuta al iniciar el juego
# Aqui definimos clases, funciones y logica del juego

init python:

    # ============================================================
    # CLASE BASE: FichaBase
    # ============================================================
    # Esta es la clase madre de todas las unidades del juego
    # Contiene los atributos y metodos que comparten todas las fichas
    # Todas las demas clases (Mago, General, etc.) heredan de esta

    class FichaBase:
        """
        Clase base para todas las unidades.
        Contiene atributos comunes y metodos basicos.
        """

        # CONSTRUCTOR: se ejecuta cuando creamos una nueva ficha
        # Recibe todos los parametros necesarios para crear una unidad
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, x, y):
            self.__clase = clase          # Nombre de la unidad (ej: "Guerrero", "Mago")
            self.__vida = vida            # Puntos de vida actuales de la unidad
            self.__ataque = ataque        # Poder de ataque base de la unidad
            self.__defensa = defensa      # Puntos de defensa (reducen el danio recibido)
            self.__punto_mov = punto_mov  # Cantidad de casillas que puede moverse por turno
            self.__rango = rango          # Distancia maxima a la que puede atacar
            self.__danio = danio          # Danio base (se usa para ataques especiales)

            # Coordenadas de la unidad en el tablero (x = columna, y = fila)
            self.__x = x
            self.__y = y

            # Booleano: True si la unidad esta /viva en el tablero
            # Cuando una unidad muere, se pone False y desaparece
            self.__ = True

        # METODO: mover la ficha a nuevas coordenadas
        # Simplemente actualiza los atributos x e y con los nuevos valores
        def mover(self, x, y):
            """Mueve la ficha a nuevas coordenadas."""
            self.__x = x  # Asigna la nueva coordenada X
            self.__y = y  # Asigna la nueva coordenada Y

        # METODO: recibir danio sin aplicar defensa
        # Resta el danio directamente a la vida de la unidad
        # Nota: este metodo se usa DESPUES de aplicar la defensa
        def recibir(self, danio):
            """Resta vida al recibir danio."""
            self.__vida -= danio  # Resta el danio a la vida actual

        # METODO: calcular el danio final aplicando la defensa
        # El danio final = danio_recibido - defensa
        # Si el resultado es negativo, se convierte en 0 (no se puede curar con un ataque)
        # Retorna el danio final que realmente se aplicara
        def defenderse(self, danio_recibido):
            """
            Calcula el danio final restando la defensa.
            Si la defensa es mayor que el danio, el danio se vuelve 0.
            """
            danio_final = danio_recibido - self.__defensa  # Aplica la defensa al danio
            if danio_final < 0:  # Si el danio es negativo, lo convertimos a 0
                danio_final = 0
            return danio_final  # Retorna el danio final a aplicar

        # METODO: mostrar informacion basica de la ficha en la terminal
        # Usa print() para mostrar en la consola (no en la floaterfaz de Ren'Py)
        def mostrar_info(self):
            """Muestra informacion basica de la ficha."""
            print(
                f"Clase: {self.__clase}, HP: {self.__vida}, ATK: {self.__ataque}, "
                f"DEF: {self.__defensa}, PTO MOV: {self.__punto_mov}, RANGO: {self.__rango}"
            )

        # METODO: ataque generico de la unidad
        # Verifica si el objetivo esta dentro del rango de ataque
        # Si esta en rango, aplica el danio al objetivo
        # Si no, muestra un mensaje de "Fuera de rango"
        def atacar(self, objetivo):
            """
            Metodo generico de ataque.
            Resta vida al objetivo usando el danio propio.
            """
            # Verifica si la distancia al objetivo es menor o igual al rango
            if self.__rango >= self.__distancia_a(objetivo):
                objetivo.recibir(self.__danio)  # Aplica el danio al objetivo
                print(f"{self.__clase} ataca a {objetivo.clase} por {self.__danio} de danio.")
            else:
                print(f"Fuera de rango! No puedo atacar.")

        # METODO: calcular la distancia Manhattan entre dos fichas
        # La distancia Manhattan = |x1 - x2| + |y1 - y2|
        # Es la distancia que recorre una torre en ajedrez (movimiento en L)
        def distancia_a(self, otra_ficha):
            """Calcula la distancia Manhattan entre dos fichas."""
            return abs(self.__x - otra_ficha.x) + abs(self.__y - otra_ficha.y)


    # ============================================================
    # CLASE MAGO (hereda de FichaBase)
    # ============================================================
    # La clase Mago es una especializacion de FichaBase
    # Hereda todos los atributos y metodos de FichaBase
    # Agrega el atributo 'magia' y metodos especificos de mago
    # CORREGIDO: ahora la indentacion esta al mismo nivel que FichaBase

    class Mago(FichaBase):
        """
        Unidad magica con atributo 'magia' y habilidades especiales.
        """

        # CONSTRUCTOR de Mago
        # Llama al constructor de la clase base (super().__init__)
        # Luego agrega el atributo extra 'magia'
        def __init__(self, clase, vida, ataque, defensa, punto_mov, rango, danio, magia, x, y):
            # Llama al constructor de FichaBase con todos los parametros base
            super().__init__(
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
            self.__magia = magia  # Atributo extra: puntos de magia del mago

        # METODO: ataque simple del mago
        # Por ahora solo imprime un mensaje
        # En una version mas avanzada, podria hacer danio extra basado en magia
        def ataque_basico(self):
            """Ataque simple de mago."""
            print("Bola de fuego!")  # Mensaje de ataque basico
            # Aqui se podria agregar logica de danio extra por magia

        # METODO: ataque especial del mago
        # Ataque poderoso que podria consumir magia
        # Por ahora solo imprime un mensaje
        def ataque_especial(self):
            """Ataque poderoso que consume mana o magia."""
            print("Doom!")  # Mensaje de ataque especial
            # Podria usar self.__magia para calcular danio extra

        # METODO: potenciador de magia para tropas aliadas
        # Calcula y retorna el incremento porcentual (10% de la magia actual)
        # No modifica nada directamente, solo retorna el valor
        def potenciador(self):
            """
            Aumenta temporalmente la magia de las tropas aliadas.
            Retorna el incremento porcentual (10% de la magia actual).
            """
            print("Las tropas aliadas de clase mago aumentan su magia un 10%")
            return (self.__magia * 10) / 100  # Calcula el 10% de la magia actual

        # METODO SOBRESCRITO: mostrar_info() con magia incluida
        # Reemplaza el metodo de FichaBase para incluir el atributo magia
        def mostrar_info(self):
            """Sobrescribe el metodo base para incluir magia."""
            print(
                f"Clase: {self.__clase}, HP: {self.__vida}, ATK: {self.__ataque}, "
                f"DEF: {self.__defensa}, PTO MOV: {self.__punto_mov}, RANGO: {self.__rango}, "
                f"MAGIA: {self.__magia}"  # Incluye la magia en la informacion
            )

        # METODO: recibir danio aplicando defensa primero
        # Primero calcula el danio final con defenderse()
        # Luego resta ese danio a la vida
        def recibir_danio(self, danio_bruto):
            """Aplica la defensa antes de restar vida."""
            danio_final = self.__defenderse(danio_bruto)  # Calcula danio con defensa
            self.__vida -= danio_final  # Resta el danio final a la vida
            print(f"{self.__clase} recibe {danio_final} de danio (defensa reducida).")


    # ============================================================
    # CLASE GENERAL (hereda de FichaBase)
    # ============================================================
    # CORREGIDO: ahora esta al mismo nivel que FichaBase y Mago
    # General es una unidad de liderazgo con habilidades de potenciacion

    class General(FichaBase):
        """
        Unidad de liderazgo con habilidades de potenciacion.
        """

        # No tiene constructor propio, usa el de FichaBase
        # No tiene atributos extra, pero tiene habilidades especiales

        # METODO: calcular el danio total del General
        # Suma el ataque base y el danio base
        # Esto se usa en lugar de usar solo 'danio' como en FichaBase
        def ataques(self):
            """Retorna el danio total sumando ataque y danio base."""
            return self.__danio + self.__ataque  # Retorna la suma de ambos

        # METODO: potenciador para aliados cercanos
        # Aumenta el ataque de aliados en un 10% (factor 0.10)
        # Recibe el ataque del aliado y retorna el incremento
        def potenciador_cercano(self, ataque_aliado):
            """Aumenta el ataque de aliados cercanos en 10%."""
            return ataque_aliado * 0.10  # Retorna el 10% del ataque del aliado

        # METODO: potenciador para aliados lejanos
        # Aumenta el ataque de aliados en un 5% (factor 0.05)
        # Recibe el ataque del aliado y retorna el incremento
        def potenciador_lejano(self, ataque_aliado):
            """Aumenta el ataque de aliados lejanos en 5%."""
            return ataque_aliado * 0.05  # Retorna el 5% del ataque del aliado

        # METODO SOBRESCRITO: atacar() del General
        # Usa ataques() en lugar de danio para calcular el danio total
        # El resto de la logica es igual al atacar() de FichaBase
        def atacar(self, objetivo):
            danio_total = self.__ataques()  # Calcula danio total con ataques()
            # Verifica si el objetivo esta en rango
            if self.__rango >= self.__distancia_a(objetivo):
                objetivo.recibir(danio_total)  # Aplica el danio total al objetivo
                print(f"{self.__clase} ataca a {objetivo.clase} por {danio_total} de danio.")
            else:
                print(f"Fuera de rango!")


    # ============================================================
    # UNIDADES DE PRUEBA
    # ============================================================
    # CORREGIDO: ahora esta al mismo nivel que las clases
    # Creamos una lista con tres unidades de ejemplo
    # Esta lista se puede usar para pruebas o para poblar el tablero

    unidades = [
        Mago(
            "Mago",     # clase
            100,        # vida
            20,         # ataque
            10,         # defensa
            4,          # punto_mov
            3,          # rango
            30,         # danio
            50,         # magia
            2,          # x
            3           # y
        ),
        Mago(
            "Archimago",  # clase
            150,          # vida
            30,           # ataque
            15,           # defensa
            4,            # punto_mov
            4,            # rango
            50,           # danio
            80,           # magia
            7,            # x
            5             # y
        ),
        General(
            "General",   # clase
            200,         # vida
            40,          # ataque
            25,          # defensa
            3,           # punto_mov
            1,           # rango
            60,          # danio
            5,           # x
            1            # y
        )
    ]


    # ============================================================
    # FUNCIONES DE floatERACCION (RENPY)
    # ============================================================
    # CORREGIDO: ahora estan al mismo nivel que las clases
    # Estas funciones se usan para manejar la floateraccion del jugador con el tablero

    # FUNCION: guardar la coordenada destino al hacer clic en una casilla
    # Recibe las coordenadas x e y de la casilla donde se hizo clic
    # Guarda esas coordenadas en las variables globales destino_x y destino_y
    def click_casilla(x, y):
        """
        Funcion llamada al hacer clic en una casilla del tablero.
        Guarda la coordenada destino para el movimiento.
        """
        store.destino_x = x  # Guarda la coordenada X destino en el store de Ren'Py
        store.destino_y = y  # Guarda la coordenada Y destino en el store de Ren'Py
        # Nota: el movimiento real se dispara desde actualizar_movimiento()

    # FUNCION: mover al jugador paso a paso hacia el destino
    # Se ejecuta cada frame o cada vez que se actualiza el juego
    # Retorna True si hubo movimiento, False si ya llego al destino
    def actualizar_movimiento():
        """
        Mueve al jugador (o a la ficha seleccionada) hacia el destino
        paso a paso. Tambien detecta colisiones con unidades en el camino.
        Retorna True si hubo movimiento, False si ya llego.
        """
        movio = False  # Variable que indica si se movio en este paso

        # MOVIMIENTO HORIZONTAL:
        # Si el jugador esta a la izquierda del destino, se mueve a la derecha (+1)
        if store.jugador_x < store.destino_x:
            store.jugador_x += 1  # Aumenta X en 1
            movio = True  # Hubo movimiento

        # Si el jugador esta a la derecha del destino, se mueve a la izquierda (-1)
        elif store.jugador_x > store.destino_x:
            store.jugador_x -= 1  # Disminuye X en 1
            movio = True  # Hubo movimiento

        # MOVIMIENTO VERTICAL:
        # Solo se ejecuta si NO hubo movimiento horizontal (elif)
        # Esto hace que el movimiento sea en forma de L: primero horizontal, luego vertical
        # Si el jugador esta arriba del destino, se mueve hacia abajo (+1)
        elif store.jugador_y < store.destino_y:
            store.jugador_y += 1  # Aumenta Y en 1
            movio = True  # Hubo movimiento

        # Si el jugador esta abajo del destino, se mueve hacia arriba (-1)
        elif store.jugador_y > store.destino_y:
            store.jugador_y -= 1  # Disminuye Y en 1
            movio = True  # Hubo movimiento

        # VERIFICAR COLISIONES:
        # Despues de moverse, verifica si el jugador esta en la misma casilla
        # que alguna unidad  (viva)
        # Recorre todas las unidades en la lista 'unidades' (accesible globalmente)
        for unidad in unidades:
            # Verifica si la unidad es  Y esta en la misma casilla que el jugador
            if (unidad. and
                unidad.x == store.jugador_x and
                unidad.y == store.jugador_y):

                # Si encuentra una unidad, muestra una notificacion en pantalla
                renpy.notify(
                    "Encontraste un " + unidad.clase  # Mensaje con el nombre de la unidad
                )
                # Aca se podria iniciar combate o mostrar un menu de opciones

        # Retorna True si hubo movimiento, False si ya llego al destino
        return movio

    # ============================================================
    # FIN DEL BLOQUE init python
    # ============================================================

# ============================================================
# NOTA: El codigo que sigue (labels, menus, etc.) va FUERA del bloque init python
# Aqui se escribe la historia y la floaterfaz del juego
# Ejemplo de como se usaria el codigo anterior en Ren'Py:
# ============================================================

# label start:
#     "Bienvenido al juego de estrategia"
#     "El jugador esta en ([jugador_x], [jugador_y])"
#     
#     menu:
#         "Mover a la derecha":
#             $ destino_x = jugador_x + 1
#             $ destino_y = jugador_y
#             $ actualizar_movimiento()
#             "Te moviste a ([jugador_x], [jugador_y])"
#         "Ver unidades":
#             $ texto = ""
#             for unidad in unidades:
#                 $ texto += f"{unidad.clase} en ({unidad.x}, {unidad.y})\n"
#             $ renpy.say(None, texto)
#     
#     return  # Termina el juego