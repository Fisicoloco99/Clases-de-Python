import random  # type: ignore

palos = ["Treboles", "Diamante", "Corazones", "Pica"]
valores = {
    "As": 11,
    "Uno": 1,
    "Dos": 2,
    "Tres": 3,
    "Cuatro": 4,
    "Cinco": 5,
    "Seis": 6,
    "Siete": 7,
    "Ocho": 8,
    "Nueve": 9,
    "Rey": 10,
    "Reina": 10,
}


# Creo la carta com su valor y palo
class Carta:
    def __init__(self, valor, palo):
        self.valor = valor
        self.palo = palo
        self.puntos = valores[
            valor
        ]  # aca uso el valor de los puntos, o sea, accedi al diccionario

    def __str__(self):  # aca uso el metodo para que despues lo muestre directamente
        return f"La carta es:{self.valor} de {self.palo}"

    def mostrar(self):
        print(self.__str__())  # aca muestra directamente


class Mazo:
    def __init__(self):
        self.cartas = []  # mazo vacio

    def crear_barajas(self):
        for palo in palos:  # accede a palos
            for valor in valores:  # accede a valores
                carta = Carta(valor, palo)  # crea las cartas
                self.cartas.append(
                    carta
                )  # aca se agregan al self.cartas y se crea el mazo de cartas

    def mezclar(self):
        random.shuffle(
            self.cartas
        )  # aca lo desordena, no habria problema y no tendria que usar el random.choice para elegir del diccionario valores y demas.

    def repartir_carta(self):
        if (len(self.cartas) > 0):  # aca es si el tamaño de las cartas que tengo son mas grandes que cero se deberia poder añadir cartas
            return (self.cartas.pop())  # aca me agrega una carta, que seria la ultima o al ultimo lugar.
        else:
            print("No hay más cartas en el mazo")
            return None


class Mano:
    def __init__(self, nombre):
        self.nombre = nombre  # asi dice quien agarro cartas y para poder diferenciar entre cpu y jugador
        self.cartas = []  # Aca cada uno tiene su propio mazo vacio de cartas

    def agregar_cartas(self, carta):
        if carta not in self.cartas:  # si carta no esta en el mazo propio
            self.cartas.append(carta)  # aca se agregaria en cartas de cada uno

    def mostrar(self):
        # Muestra todas las cartas del mazo
        for carta in self.cartas:
            carta.mostrar()
    def calcular_total(self):
        total = 0
        for carta in self.cartas:  # recorro cartas en cartas
            total += carta.puntos
        return total


# Paso a paso
# 1.Creo el mazo
mazo_cartas = Mazo()
# 2.Una vez que el mazo existe creo las cartas
mazo_cartas.crear_barajas()
# 3.Una vez que las cartas existen las mezclo
mazo_cartas.mezclar()
# 4.Creo la computadora y el jugador
computadora = Mano("Computadora")
jugador = Mano("Nahuel")
# 5.Reparto las cartas
for i in range(2):
    # se reparten dos cartas
    carta = mazo_cartas.repartir_carta()
    # aca se deberia agregar a la mano de Nahuel y la IA
    computadora.agregar_cartas(carta)

    carta = mazo_cartas.repartir_carta()
    jugador.agregar_cartas(carta)


print("=" * 30)
print("Mostrar cartas")
print("=" * 30)
jugador.mostrar()
computadora.mostrar()

print("=" * 20)
print("Blackjack")
print("=" * 20)
while True:
    print("1.Ver carta")
    print("2.Añadir carta")
    print("3.Quedarse")
    print("Elegi escribiendo por numero y no por letra")
    opcion = int(input("¿Que vas a hacer?"))
    if opcion == 1:
        print("Elegiste ver cartas")
        jugador.mostrar()
        print(f"Puntos: {jugador.calcular_total()}")
        if jugador.calcular_total() ==21:
            print('Ganaste!')
            break
    elif opcion == 2:
        print("Elegiste añadir carta!")
        carta = mazo_cartas.repartir_carta()
        if carta is not None:
            jugador.agregar_cartas(carta)
            print("Te salió:")
            carta.mostrar()
            print(f"Tus puntos ahora: {jugador.calcular_total()}")
            # Si te pasas de 21, perdes automáticamente
            if jugador.calcular_total() > 21:
                print("Te pasaste de 21. Perdiste!")
                break
            elif jugador.calcular_total() ==21:
                print('Ganaste!')
                break

    elif opcion == 3:
        print("Elegiste quedarse")
        print(f"Tus puntos son:{jugador.calcular_total()}")
        jugador.mostrar()
        print("Podes pedir una carta mas!")
        print("Elegi escribiendo por numero y no por letra")
        print("1.Para pedir una carta mas")
        print("2.Para quedarse")
        subopcion = int(input("¿Que vas a hacer?"))
        if subopcion == 1:
            print("Elegiste añadir carta!")
            carta = mazo_cartas.repartir_carta()
            if carta is not None:
                jugador.agregar_cartas(carta)
                print("Te salio:")
                carta.mostrar()
                print(f"Tus puntos ahora: {jugador.calcular_total()}")
                # Si te pasas de 21, perdes automaticamente
                if jugador.calcular_total() > 21:
                    print("Te pasaste de 21. Perdiste!")
                    break
            else:
                print("No quedan cartas. Empate.")
                break
        elif subopcion == 2:
            print("Elegiste plantarte!")
            print(f"Te plantaste con {jugador.calcular_total()}")
            while computadora.calcular_total() < 21:
                carta = mazo_cartas.repartir_carta()
                if carta is not None:
                    computadora.agregar_cartas(carta)
                    print("Le salio:")
                    carta.mostrar()
                    print(f"Los puntos ahora de la IA: {computadora.calcular_total()}")
                # Si se pasa de 21, pierde automaticamente
                if computadora.calcular_total() > 21:
                    print('Ganaste')
                    break
                elif computadora.calcular_total() >= jugador.calcular_total():
                    print("Gano la computadora")
                    print('Perdiste!')
                    break
                else:
                    print("Ganaste")
                    break
