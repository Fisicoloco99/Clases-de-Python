# ============================================================
# 7-7-2026  Clases de abstraccion y su importancia
# ============================================================

# Importamos las herramientas para clases abstractas
from abc import ABC, abstractmethod


# ============================================================
# CLASE ABSTRACTA: ArchiMagoAbstracto
# ============================================================
# Esta clase abstracta define el "contrato" que deben cumplir
# todos los archimagos. No se puede instanciar directamente.
class ArchiMagoAbstracto(ABC):
    # Constructor: recibe los atributos basicos de un archimago
    def __init__(self, clase, vida, ataque, defensa, magia, x, y):
        self.clase = clase
        self.vida = vida
        self.ataque = ataque
        self.defensa = defensa
        self.magia = magia
        self.x = x  # coordenada x (como incognita)
        self.y = y

    # Metodo abstracto: obliga a las subclases a implementar ataque_basico
    @abstractmethod
    def ataque_basico(self, objetivo):
        try:
            costo_de_magia = 100
            if self.magia >= costo_de_magia:
                self.magia -= costo_de_magia

                print(
                    f"Hechizo de Fuego: Vollzanbel! ATK:{self.ataque}, Magia restante:{self.magia}"
                )
                # Llamamos a defenderse_recibir_danio del objetivo pasando el ataque
                danio_ataque_basico = objetivo.defenderse_recibir_danio(self.ataque)
                return danio_ataque_basico
            else:
                self.magia += 250
                print("No posees suficiente magia")
                print("Magia recargada, pero te atacan!")
                self.mostrar_info()
                return 0
         except:  except:ion as e:
            print("Error en conseguir ataque:", e)

    # Metodo abstracto: obliga a implementar defenderse_recibir_danio
    @abstractmethod
    def defenderse_recibir_danio(self, danio_recibido):
        self.defensa = self.defensa - danio_recibido
        if self.defensa < 0:
            danio_a_vida = -self.defensa
            self.vida = self.vida - danio_a_vida
            if self.defensa == 0:
                self.defensa += 100  # regeneracion de defensa
            if self.vida < 0:
                self.vida = 0
                return danio_a_vida
            else:
                return 0
        else:
            return 0

    # Metodo abstracto: obliga a implementar magia_de_vuelo
    @abstractmethod
    def magia_de_vuelo(self, x, y):
        try:
            if self.magia >= 200:
                self.magia -= 150
                self.x = x  # Se actualiza la coordenada x
                self.y = y  # Se actualiza la coordenada y
                print(f"El Archimago usa Magia de vuelo! Magia restante:{self.magia}")
                return True
            else:
                print("NO tenes suficiente magia! No podes volar!")
                self.mostrar_info()
                return False
         except:  except:ion as e:
            print("Error en conseguir magia de vuelo:", e)

    # Metodo concreto (no abstracto): se hereda tal cual
    def mostrar_info(self):
        print(
            f"La clase del personaje:{self.clase},HP:{self.vida},ATQ:{self.ataque},DEF:{self.defensa}"
        )


# ============================================================
# COMPOSICION DE OBJETOS: creamos un arma para el clerigo
# ============================================================
class Cruz_Maldita_de_los_mil_infiernos:
    def __init__(self, nombre, danio):
        self.nombre = nombre
        self.danio = danio


# ============================================================
# CLASE CONCRETA: ClerigoAbstracto (hereda de ArchiMagoAbstracto)
# ============================================================
class ClerigoAbstracto(ArchiMagoAbstracto):
    # Constructor: recibe solo x, y y un arma (composicion)
    # Ahora se agrega el parametro arma y se pasa correctamente al padre
    def __init__(self, x, y, arma):
        # Llamada al constructor del padre con valores fijos
        # y pasando el arma como argumento extra (se guarda en self.arma)
        super().__init__(
            clase="Mago Santo Oscuro de la Perdicion",
            vida=200,
            ataque=300,
            defensa=1000,
            magia=5,
            x=x,  # se reacomodo asi en mi computadora porque uso Black Formatter
            y=y,
        )
        self.arma = arma  # composicion: el clerigo tiene un arma

    # Implementacion obligatoria de ataque_basico
    def ataque_basico(self, objetivo):
        try:
            costo_de_magia = 100
            if self.magia >= costo_de_magia:
                self.magia -= costo_de_magia
                print(
                    f"Hechizo de Fuego: Vollzanbel! ATK:{self.ataque}, Magia restante:{self.magia}"
                )
                danio_ataque_basico = objetivo.defenderse_recibir_danio(self.ataque)
                return danio_ataque_basico
            else:
                self.magia += 250
                print("No posees suficiente magia")
                print("Magia recargada, pero te atacan!")
                self.mostrar_info()
                return 0
         except:  except:ion as e:
            print("Error en conseguir ataque:", e)

    # Implementacion obligatoria de magia_de_vuelo
    def magia_de_vuelo(self, x, y):
        try:
            if self.magia >= 200:
                self.magia -= 150
                self.x = x
                self.y = y
                print(f"El Archimago usa Magia de vuelo! Magia restante:{self.magia}")
                return True
            else:
                print("NO tenes suficiente magia! No podes volar!")
                self.mostrar_info()
                return False
         except:  except:ion as e:
            print("Error en conseguir magia de vuelo:", e)

    # Implementacion obligatoria de defenderse_recibir_danio
    def defenderse_recibir_danio(self, danio_recibido):
        self.defensa = self.defensa - danio_recibido
        if self.defensa < 0:
            danio_a_vida = -self.defensa
            self.vida = self.vida - danio_a_vida
            if self.defensa == 0:
                self.defensa += 100
            if self.vida < 0:
                self.vida = 0
                return danio_a_vida
            else:
                return 0
        else:
            return 0

    # Podemos sobrescribir mostrar_info para incluir el arma (opcional)
    def mostrar_info(self):
        print(
            f"La clase del personaje:{self.clase},HP:{self.vida},ATQ:{self.ataque},DEF:{self.defensa},ARMA:{self.arma.nombre if self.arma else 'Ninguna'}"
        )  # le agregue un extra para que diga si el clerigo tiene arma o no, nada Dato de Color


# ============================================================
# PRUEBA DE CLERIGO
# ============================================================
# Creamos un arma
cruz = Cruz_Maldita_de_los_mil_infiernos("Cruz Maldita", 999)

# Creamos un clerigo con el arma (composicion)
Mago_Santo_Oscuro_de_la_perdicion = ClerigoAbstracto(2, 4, cruz)
Mago_Santo_Oscuro_de_la_perdicion.mostrar_info()

# NOTA: No se puede instanciar ArchiMagoAbstracto porque es abstracta
# Mago_oscuro = ArchiMagoAbstracto()  # Esto daria error


# ============================================================
# METODOS ESTATICOS
# ============================================================
# Los metodos estaticos pertenecen a la clase, no al objeto.
# No usan self ni cls, se llaman directamente desde la clase.
class sumador:
    @staticmethod
    def suma(a, b):
        return a + b


# Uso: sin crear objeto
res = sumador.suma(2, 4)
print("Resultado de suma estatica:", res)


# ============================================================
# CLASE LICH (CORREGIDA)
# ============================================================
# CORREGIDO: la indentacion y el nombre del constructor
class Lich:
    # CORREGIDO: __init__ con dos guiones bajos
    def __init__(
        self,
        clase,
        vida,
        ataque,
        defensa,
        punto_mov,
        rango,
        danio,
        x,
        y,
        ,
        ataque_aliado,
        turnos_restantes_ataque_especial,
    ):
        self.__clase = clase
        self.__vida = vida
        self.__ataque = ataque
        self.__defensa = defensa
        self.__punto_mov = punto_mov
        self.__rango = rango
        self.__danio = danio
        self.__x = x
        self.__y = y
        self.__ = 
        self.__ataque_aliado = ataque_aliado
        self.__cooldown = turnos_restantes_ataque_especial

    # Metodo de clase: usa cls en lugar de self, trabaja sobre la clase
    @classmethod
    def ataque_basico(cls):
        print("Orbe de sombras! (Metodo de clase - sin instancia)")
        # return cls.__ataque  # Esto daria error porque no hay instancia
        return 0

    # Podemos agregar un metodo de instancia para ataque
    def ataque_instancia(self):
        print(f"Orbe de sombras! Ataque: {self.__ataque}")
        return self.__ataque


# Consultar al profe sobre mas informacion sobre Metodo Clase, preciso de mas INFORMACION!

# ============================================================
# COMENTARIOS
# ============================================================
# Las clases abstractas (ABC) son plantillas que no se pueden instanciar.
# Sirven para definir metodos que las subclases deben implementar.
# La composicion de objetos es cuando un objeto contiene a otro (como el arma en el clerigo).
# Los metodos estaticos (@staticmethod) pertenecen a la clase y se llaman sin crear objeto.
# Los metodos de clase (@classmethod) reciben la clase (cls) en lugar de self.
