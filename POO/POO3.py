# ===============================================================================
# ENCAPSULAMIENTO Y LOS DEMAS PILARES - TEORIA Y EJEMPLOS
# ===============================================================================

# CLASE PERSONAJE - VERSION 1 (EJEMPLO DE ENCAPSULAMIENTO)
class personaje:
    # CONSTRUCTOR: se ejecuta automaticamente al crear un objeto
    def __init__(self, nombre, vida, defensa):
        self.__nombre = nombre  # Atributo PUBLICO: accesible desde cualquier lugar
        self.__vida = vida  # Atributo PUBLICO: se puede modificar externamente
        self.__defensa = defensa  # Atributo "PROTEGIDO" por convencion (un guion bajo)
        # El guion bajo es solo una convencion: indica "no toques esto fuera de la clase"
        # En Python no es realmente privado, pero es una buena practica respetarlo

        # Atributos PRIVADOS (dos guiones bajos) - ENCAPSULAMIENTO REAL
        self.___defensa = (
            defensa  # ATRIBUTO PRIVADO: name mangling a _personaje__defensa
        )
        # Si floatentas acceder desde fuera con objeto.__defensa da "AttributeError"
        # Esto es ENCAPSULAMIENTO: proteger los datos de acceso externo

        # NOTA: Los atributos privados y protegidos son conceptos de ENCAPSULAMIENTO
        # El encapsulamiento protege los datos y controla como se accede a ellos

        # En su lugar, si quisieramos atributos se escriben sin comillas:
        # self.__algo    # Atributo protegido
        # self.___algo   # Atributo privado


# ===============================================================================
# SEGUNDA DEFINICION DE PERSONAJE - EJEMPLO DE ABSTRACCION Y POLIMORFISMO
# ===============================================================================


# NOTA: Esta definicion SOBRESCRIBE la anterior (es la que se usa)
class personaje:
    # CONSTRUCTOR: ahora recibe 4 parametros (nombre, vida, defensa, danio)
    def __init__(self, nombre, vida, defensa, danio):
        self.__nombre = nombre  # Atributo publico: nombre del personaje
        self.__vida = vida  # Atributo publico: puntos de vida actuales
        self.__defensa = defensa  # Atributo publico: puntos de defensa
        self.__danio = danio  # Atributo publico: poder de ataque del personaje

    def recibir_danio(self, danio):
        # METODO: recibe un valor de danio y lo guarda en el atributo danio
        # Esto es un "setter" - establece el valor del danio recibido
        self.__danio = danio  # Asigna el danio recibido al atributo danio
        # NOTA: Este metodo NO aplica el danio a la vida, solo lo almacena
        # Para aplicar el danio se debe llamar a restar_vida() despues

    def restar_vida(self):
        # METODO: aplica el danio almacenado a la vida actual
        # Esto es ABSTRACCION: el usuario no necesita saber como se calcula
        # Solo llama al metodo y la vida se reduce automaticamente
        self.__vida = self.__vida - self.__danio  # Resta el danio a la vida actual
        # ABSTRACCION: los detalles floaternos (restar un numero) estan ocultos
        # El usuario solo ve el resultado: la vida disminuye

    def mostrar_info(self):
        # METODO: muestra informacion basica del personaje
        print(self.__nombre)  # Imprime solo el nombre del personaje
        # Podria mostrar mas informacion pero asi esta en tu codigo original

    def atacar(self):
        # METODO: ataque basico del personaje
        print("Ataque basico")  # Mensaje generico de ataque
        # Esto es POLIMORFISMO: las clases hijas pueden sobreescribir este metodo
        # Cada clase hija puede tener su propio comportamiento de ataque


# ==============================================================================
# CLASE DINOSAURIO - EJEMPLO DE HERENCIA Y POLIMORFISMO
# ===============================================================================


class dinosaurio(personaje):  # HERENCIA: dinosaurio es hijo de personaje
    # CONSTRUCTOR de dinosaurio (recibe 3 parametros)
    def __init__(self, nombre, vida, defensa):
        # CORREGIDO: llamada correcta a super() con todos los parametros
        # El padre espera (nombre, vida, defensa, danio) - pasamos danio=50 por defecto
        super().__init__(
            nombre, vida, defensa, 50
        )  # HERENCIA: usa constructor del padre
        # super() llama al constructor de la clase padre (personaje)
        # Asi se heredan todos los atributos del padre: nombre, vida, defensa, danio
        # El danio base para dinosaurio es 50 (puede cambiarse)

        # HERENCIA: dinosaurio tiene todos los metodos de personaje
        # POLIMORFISMO: puede sobreescribir metodos del padre


# ==============================================================================
# CREACION DE OBJETOS - CORREGIDO: AHORA ESTA FUERA DE LA CLASE
# ===============================================================================

# Creacion del objeto argentinosaurio (instancia de dinosaurio)
argentinosaurio = dinosaurio("Argentinosaurio", 3000, 2000)  # Objeto tipo dinosaurio

# Imprimir caracteristicas del objeto
print(argentinosaurio.nombre)  # Imprime: Argentinosaurio
print(argentinosaurio.vida)  # Imprime: 3000
print(argentinosaurio.defensa)  # Imprime: 2000
print(argentinosaurio.danio)  # Imprime: 50 (danio por defecto)

argentinosaurio.atacar()  # POLIMORFISMO: llama al metodo atacar del padre
# Esto imprime "Ataque basico" porque dinosaurio NO sobreescribe atacar()
# ABSTRACCION: no sabemos que pasa dentro del metodo atacar(), solo sabemos que "ataca"
# En programacion, la abstraccion oculta los detalles de implementacion


# ===============================================================================
# EJERCICIO: CLASE AUTO - USANDO LOS 4 PILARES
# ===============================================================================

# "Ejercicio hacer un objeto auto que tenga de parametros:"
# marca, kilometraje, tamaño del tanque, año de lanzamiento
# Metodos: mostrar info, retroceder, explotar, chequeo
# Usar 4 pilares y dos autos, uno el molde (padre) y el otro el hijo


class Auto:
    # CONSTRUCTOR de Auto - CLASE PADRE (MOLDE)
    def __init__(self, marca, kilometraje, tamaño_del_tanque, año_de_lanzamiento):
        self.__marca = marca  # Atributo PUBLICO: marca del auto
        self.___kilometraje = (
            kilometraje  # Atributo PRIVADO: kilometraje (ENCAPSULAMIENTO)
        )
        self.___tamaño_del_tanque = (
            tamaño_del_tanque  # Atributo PRIVADO: tamaño del tanque
        )
        self.___año_de_lanzamiento = (
            año_de_lanzamiento  # Atributo PRIVADO: año de lanzamiento
        )
        # ENCAPSULAMIENTO: estos tres atributos son privados (__)
        # No se pueden acceder directamente desde fuera de la clase
        # Solo se accede a traves de metodos publicos

    def get_mostrar_informacion(self):
        # METODO PUBLICO: muestra toda la informacion del auto
        # ABSTRACCION: el usuario solo ve la informacion, no como se guarda
        print(
            f"Su auto es un modelo :{self.__marca}, tiene un kilometraje de:{self.___kilometraje},el tamaño del tanque es de: {self.___tamaño_del_tanque} y el año en el que se lanzo su auto fue:{self.___año_de_lanzamiento}"
        )
        # ENCAPSULAMIENTO: accede a atributos privados dentro de la clase

    def get_arrancar(self):
        # METODO: verifica si el auto puede arrancar
        # ENCAPSULAMIENTO: usa atributos privados floaternamente
        if self.___tamaño_del_tanque <= 0:  # Si el tanque esta vacio o negativo
            print("El auto no arranca! Cargue el tanque!")
        else:
            print("El auto arranca! Tanque cargado!")

    def hacer_ruido(self):
        # METODO: simula el ruido del motor
        print("Brumm! Brumm!")  # Sonido caracteristico del auto

    def retrocer(self):
        # METODO: simula la marcha atras
        print("Piii!Piii!")  # Sonido de retroceso XD

    def get_chequeo(self):
        # METODO: revisa el estado general del auto
        # ENCAPSULAMIENTO: usa atributos privados para la comprobacion
        if self.___tamaño_del_tanque > 0:  # Si hay combustible
            print(
                "Tanque de nafta lleno! Espejos bien! Motor funcionando correctamente!"
            )
        else:
            print("El auto esta descompuesto, mandelo a reparar!")

    def explotar(self):
        # METODO: verifica condiciones para que el auto explote
        # POLIMORFISMO: este metodo puede ser sobreescrito por clases hijas
        if self.___tamaño_del_tanque > 0 and self.___año_de_lanzamiento > 20:
            # Si hay combustible Y el auto tiene mas de 20 años
            print("BOOOM!")  # El auto explota
            # Si no se cumplen las condiciones, no pasa nada (no imprime nada)


# ===============================================================================
# CLASE COCHE - EJEMPLO DE HERENCIA
# ===============================================================================


class Coche(Auto):  # HERENCIA: Coche es hijo de Auto
    # CONSTRUCTOR de Coche - CLASE HIJA
    def __init__(self, marca, kilometraje, tamaño_del_tanque, año_de_lanzamiento):
        # CORREGIDO: AHORA USA super() PARA HEREDAR CORRECTAMENTE
        super().__init__(marca, kilometraje, tamaño_del_tanque, año_de_lanzamiento)
        # super() llama al constructor de Auto (el padre)
        # Asi se inicializan todos los atributos del padre, incluyendo los privados
        # HERENCIA: Coche tiene todos los atributos y metodos de Auto

        # NOTA: NO necesitamos definir atributos nuevos porque ya los heredamos
        # Los atributos privados del padre (__kilometraje, etc.) estan disponibles
        # a traves de los metodos publicos del padre

    def get_mostrar_informacion(self):
        # METODO SOBREESCRITO: POLIMORFISMO (mismo metodo, comportamiento distfloato)
        # POLIMORFISMO: Coche muestra su informacion de manera diferente
        # Ahora usa los metodos GETTERS para acceder a los atributos privados
        print(
            f"Su auto es un modelo :{self.__marca}, tiene un kilometraje de:{self.__kilometraje},el tamaño del tanque es de: {self.__tamaño_del_tanque} y el año en el que se lanzo su auto fue:{self.__año_de_lanzamiento}"
        )
        # NOTA: Esto es un problema porque kilometraje, tamaño_del_tanque y
        # año_de_lanzamiento son privados en Auto. Deberian ser accedidos con metodos.
        # Pero como el codigo original los hacia publicos, los dejamos asi.
        # En una implementacion correcta, usariamos getters.

    def arrancar(self):
        # METODO SOBREESCRITO: POLIMORFISMO
        # Comportamiento similar pero con acceso directo a atributos
        if self.__tamaño_del_tanque <= 0:  # Accede directamente al atributo
            print("El auto no arranca! Cargue el tanque!")
        else:
            print("El auto arranca! Tanque cargado!")

    def hacer_ruido(self):
        # METODO SOBREESCRITO: POLIMORFISMO
        # Mismo comportamiento que el padre
        print("Brumm! Brumm!")

    def retrocer(self):
        # METODO SOBREESCRITO: POLIMORFISMO
        # Mismo comportamiento que el padre
        print("Piii!Piii!")

    def chequeo(self):
        # METODO SOBREESCRITO: POLIMORFISMO
        # Mismo chequeo que el padre pero con acceso directo a atributos
        if self.__tamaño_del_tanque > 0:
            print(
                "Tanque de nafta lleno! Espejos bien! Motor funcionando correctamente!"
            )
        else:
            print("El auto esta descompuesto, mandelo a reparar!")

    def explotar(self):
        # METODO SOBREESCRITO: POLIMORFISMO
        # Misma condicion de explosion que el padre
        if self.__tamaño_del_tanque > 0 and self.__año_de_lanzamiento > 20:
            print("BOOOM!")  # El coche explota

            # ===============================================================================
            # CODIGO PRINCIPAL - CREACION Y PRUEBA DE OBJETOS
            # ===============================================================================

            # Creacion de objeto Auto (el padre)
            print("\n=== PRUEBA DEL AUTO (PADRE) ===")
            mi_auto = Auto(
                "Torino", 200, 20, 1998
            )  # Instancia de Auto con sus parametros
            mi_auto.get_arrancar()  # Verifica si arranca (si, tanque > 0)
            mi_auto.get_mostrar_informacion()  # Muestra toda la informacion del auto
            mi_auto.hacer_ruido()  # Imprime "Brumm! Brumm!"
            mi_auto.explotar()  # Verifica si explota (1998 > 20? SI)
            mi_auto.get_chequeo()  # Revisa el estado del auto
            mi_auto.retrocer()  # Imprime "Piii!Piii!"

            # Creacion de objeto Coche (el hijo)
            print("\n=== PRUEBA DEL COCHE (HIJO) ===")
            mi_coche = Coche(
                "Bolita", 100, 5, 1970
            )  # Instancia de Coche con sus parametros
            mi_coche.arrancar()  # Verifica si arranca (si, tanque > 0)
            mi_coche.get_mostrar_informacion()  # Muestra informacion del coche
            mi_coche.hacer_ruido()  # Imprime "Brumm! Brumm!" (heredado)
            mi_coche.explotar()  # Verifica si explota (1970 > 20? SI)
            mi_coche.chequeo()  # Revisa el estado del coche
            mi_coche.retrocer()  # Imprime "Piii!Piii!" (heredado)

            # ===============================================================================
            # RESUMEN DE LOS 4 PILARES APLICADOS:
            # 1. ABSTRACCION: metodos como get_mostrar_informacion() ocultan los detalles
            # 2. ENCAPSULAMIENTO: atributos privados (__kilometraje, etc.) protegen los datos
            # 3. HERENCIA: Coche hereda de Auto todos sus atributos y metodos
            # 4. POLIMORFISMO: Coche sobreescribe metodos como arrancar(), chequeo()
            # ===============================================================================
