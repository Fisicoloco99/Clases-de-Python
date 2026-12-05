# ===============================================================================
# TRY CATCH (MANEJO DE ERRORES) - EJEMPLO BASICO
# ===============================================================================

# El try-catch sirve para manejar errores y evitar que el programa se cierre
# Cuando ocurre un error, en lugar de crashear, podemos mostrar un mensaje
# y continuar la ejecucion

try:  # BLOQUE TRY: floatenta ejecutar el codigo
    # floatENTA: convertir lo que el usuario escribe a un numero entero
    numero = float(
        input("Ingrese un numero:")
    )  # input() captura texto, float() lo convierte a entero
    # Si el usuario ingresa una letra, float() lanza ValueError y salta al  except:
    print("El doble del numero", numero * 2)  # Calcula y muestra el doble del numero

 except: ValueError:  # BLOQUE  except:: captura errores de tipo ValueError
    # ValueError ocurre cuando el valor no es del tipo esperado
    # Por ejemplo: si el usuario escribe "hola" en vez de un numero
    print("Ingrese un numero valido")  # Mensaje amigable en lugar de error critico
    # El programa NO se cierra, simplemente muestra este mensaje
    # y continua ejecutando el codigo que sigue

    # TIPOS DE ERRORES COMUNES EN PYTHON:
    # - ValueError: valor incorrecto (ej: letra en vez de numero)
    # - IndexError: indice fuera de rango (ej: lista[10] cuando solo tiene 5 elementos)
    # - OutOfRange: error en bucles for cuando te pasas del rango
    # - TypeError: tipo de dato incorrecto (ej: sumar string con entero)
    # - AttributeError: atributo o metodo no existe en un objeto
    # - IndentationError: indentacion incorrecta
    # - NameError: variable no definida
    # - ZeroDivisionError: division por cero


# ===============================================================================
# CALCULADORA - VERSION 1 (CON ERRORES DE LOGICA)
# ===============================================================================

print("=" * 20)  # Imprime una linea de 20 signos igual
print("CALCULADORA")  # Imprime titulo de la calculadora
print("=" * 20)  # Imprime otra linea de separacion


class Calculadora:  # CLASE CALCULADORA: molde para crear objetos calculadora
    # CONSTRUCTOR: se ejecuta al crear un objeto Calculadora
    def __init__(self, numero1, numero2):  # Recibe dos numeros al crearse
        self.__numero1 = (
            numero1  # Guarda el primer numero como atributo de la instancia
        )
        self.__numero2 = (
            numero2  # Guarda el segundo numero como atributo de la instancia
        )
        # Estos atributos son accesibles desde cualquier metodo con self.__
        # Por ejemplo: self.__numero1 se refiere al numero guardado en este objeto

    def suma_de_dos_numeros(self, numero1, numero2):
        # METODO SUMA: recibe dos numeros como parametros
        numero3 = self.__numero1 + self.__numero2  # Usa los atributos de la clase
        return numero3  # Retorna el resultado de la suma

    def resta_de_dos_numeros(self, numero1, numero2):
        # METODO RESTA: similar al metodo suma
        numero4 = self.__numero2 - self.__numero1  # Resta el primero del segundo
        return numero4  # Retorna el resultado

    def multiplicacion_de_dos(self, numero1, numero2):
        # METODO MULTIPLICACION
        numero5 = self.__numero1 * self.__numero2  # Multiplica los dos atributos
        return numero5  # Retorna el producto

    def division_de_dos_numeros(self, numero1, numero2):
        # METODO DIVISION: con validacion para evitar division por cero
        if self.__numero1 != 0:  # Verifica que el divisor (numero1) NO sea cero
            numero6 = self.__numero2 / self.__numero1  # Divide numero2 entre numero1
            return numero6  # Retorna el resultado de la division
        else:
            # Si el divisor es cero, no se puede dividir
            print("No se puede")  # Mensaje de error


print("Ahora ingrese su operacion y numeros")  # Pide operacion al usuario


print("OPCION 1: +")
print("OPCION 2: -")  # NOTA: Esto muestra "+-" pero deberia ser solo "-"
print("OPCION 3: *")
print("OPCION 4: /")
print("OPCION 5: SALIR")

op = str(input("floatroduzca su operacion: +,-.*,/"))  # Solicita el operador
# NOTA: El input muestra "+,-.*,/" pero deberia ser "+, -, *, /"

num1 = float(input("floatRODUCIR NUMERO"))  # Pide primer numero
num2 = float(input("floatRODUCIR NUMERO"))  # Pide segundo numero
# NOTA: Si el usuario ingresa texto, float() lanzara ValueError

operaciones = Calculadora(num1, num2)  # Crea un objeto Calculadora con los numeros


while True:
    if op == "+":
        try:
            print(operaciones.suma_de_dos_numeros(num1, num2))
            # Llama al metodo suma con los parametros (aunque no los usa)
            break  # Sale del bucle
        except ValueError:
            # Este  except: capturaria ValueError pero nunca ocurre en la suma
            print("Operacion Invalida! Ingrese otro numero valido!")
    elif op == "-":
        try:
            print(operaciones.resta_de_dos_numeros(num1, num2))
            # Llama al metodo resta (aunque los parametros no se usan)
            break
        except ValueError:
            print("Operacion Invalida! Ingrese otro numero valido!")
    elif op == "*":
        try:
            print(operaciones.multiplicacion_de_dos(num1, num2))
            # Llama al metodo multiplicacion
            break
        except ValueError:
            print("Operacion Invalida! Ingrese otro numero valido!")
    elif op == "/":
        try:
            print(operaciones.division_de_dos_numeros(num1, num2))
            # Llama al metodo division
            break
        except ValueError:
            print("Operacion Invalida! Ingrese otro numero valido!")
    elif op == "SALIR":
        print("Adios!Gracias por usar la calculadora, sayonara!")
        break  # Sale del bucle
    else:
        print("Operacion invalida! Ingrese un dato VALIDO!!")
    # ===============================================================================
    # NAHUEL'S GAME - (Ren'Py)
    # ===============================================================================

    # NOTA: Este es codigo para Ren'Py (motor de novelas visuales)
    # La sfloataxis es diferente a Python puro y tiene sus propias reglas

    # CORREGIDO: El codigo de Ren'Py deberia estar en un archivo .rpy
    # Pero lo dejamos como referencia con comentarios

    # init python:  # En Ren'Py, esto inicia un bloque de codigo Python puro
    # Todo lo que esta dentro de "init python:" es Python normal
    # CORREGIDO: Todo el bloque ahora tiene indentacion correcta

    # class Ficha:  # CLASE FICHA: representa una unidad en el juego
    # CONSTRUCTOR: se ejecuta al crear una ficha
    def __init__(self, vida, ataque, defensa, alcance):
        # FICHA BASICA: atributos de combate
        self.__vida = vida  # Puntos de vida de la ficha
        self.__ataque = ataque  # Poder de ataque de la ficha
        self.__defensa = defensa  # Puntos de defensa de la ficha
        self.__alcance = alcance  # Distancia a la que puede atacar
        # Estos atributos se guardan en el objeto para usarlos despues

        # NOTA: El codigo de Ren'Py que sigue (define, label, scene, show, etc.)
        # NO es Python puro, es sfloataxis de Ren'Py y deberia ir en un archivo .rpy
        # Por eso esta comentado:

        # define e = Character("Eileen")  # En Ren'Py: define un personaje llamado Eileen

        # label start:  # En Ren'Py: punto de entrada del juego
        #     scene bg room  # En Ren'Py: muestra un fondo
        #     show eileen happy  # En Ren'Py: muestra un personaje
        #     e "Has creado un nuevo juego Ren'Py."  # En Ren'Py: dialogo
        #     e "Anade una historia, imagenes y musica, ¡y puedes presentarlo al mundo!"
        #     return  # En Ren'Py: termina el juego

        # NOTA FINAL: Todo el codigo de Ren'Py deberia estar en un archivo .rpy
        # No mezclado con codigo Python normal
