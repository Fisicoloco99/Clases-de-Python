# =================================================================
# JUEGO 3: JUGADOR VS MONSTRUO (combate por turnos)
# =================================================================
# Este juego simula un combate por turnos.
# El jugador elige entre atacar, defenderse o curarse.
# - Si ataca: el jugador daña al monstruo
# - Si se defiende: recibe la mitad del daño del monstruo
# - Si se cura: recupera 100 puntos de vida
# El juego termina cuando alguien se queda sin vida.
# =================================================================

import random

# =================================================================
# FUNCIONES DEL JUEGO
# =================================================================

def conseguir_ataque_jugador():
    """Genera un ataque aleatorio para el jugador (entre 0 y 30)"""
    return random.randint(0, 30)

def conseguir_ataque_monstruo():
    """Genera un ataque aleatorio para el monstruo (entre 0 y 90)"""
    return random.randint(0, 90)

def curar(vida_jugador):
    """Cura al jugador sumando 100 puntos de vida"""
    vida_jugador = vida_jugador + 100
    print(f"Usaste poción magica curativa. Vida actual: {vida_jugador}")
    return vida_jugador

def defensa(vida_jugador, ataque_monstruo):
    """El jugador se defiende y recibe la mitad del daño"""
    vida_jugador = vida_jugador - (ataque_monstruo // 2)
    print(f"Te defendiste. Recibiste {ataque_monstruo // 2} de daño. Vida actual: {vida_jugador}")
    return vida_jugador

def atacar(vida_monstruo, ataque_jugador):
    """El jugador ataca al monstruo"""
    vida_monstruo = vida_monstruo - ataque_jugador
    print(f"Atacaste! Daño: {ataque_jugador}. Vida del monstruo: {vida_monstruo}")
    return vida_monstruo

def vida_baja(vida_monstruo):
    """Verifica si el monstruo tiene menos de la mitad de su vida máxima"""
    vida_maxima = 1000
    if vida_monstruo < (vida_maxima / 2):
        print(" El monstruo está enojado! Su ataque se duplica ")
        return True
    return False

# =================================================================
# JUEGO PRINCIPAL
# =================================================================

# Vidas iniciales
vida_jugador = 1000
vida_monstruo = 1000

# Contador de turnos
turno = 1

print("    BATALLA: JUGADOR VS MONSTRUO")

print('Vida inicial del jugador: ',vida_jugador)
print('Vida inicial del monstruo: ',vida_monstruo)


# Bucle principal: el juego continúa mientras ambos tengan vida
while vida_jugador > 0 and vida_monstruo > 0:

    print(f"\========== TURNO {turno} ==========")
    print(f"Vida jugador: {vida_jugador}")
    print(f"Vida monstruo: {vida_monstruo}")

    # 1. El jugador elige una acción
    eleccion = input('¿Qué querés hacer? (atacar / defensa / curar): ').lower()

    # 2. Generar ataques aleatorios para este turno
    ataque_jugador = conseguir_ataque_jugador()
    ataque_monstruo = conseguir_ataque_monstruo()

    # Verificar si el monstruo está enojado (vida baja)
    if vida_baja(vida_monstruo):
        ataque_monstruo = ataque_monstruo * 2

    print(f"\n Tu ataque base: {ataque_jugador}")
    print(f"Ataque del monstruo: {ataque_monstruo}")

    # 3. Acción del jugador
    if eleccion == 'atacar':
        vida_monstruo = atacar(vida_monstruo, ataque_jugador)

    elif eleccion == 'defensa':
        vida_jugador = defensa(vida_jugador, ataque_monstruo)

    elif eleccion == 'curar':
        vida_jugador = curar(vida_jugador)

    else:
        print(" Opción inválida. Perdés el turno y recibís el ataque!")
        vida_jugador = vida_jugador - ataque_monstruo
        print(f" Vida del jugador: {vida_jugador}")

    # 4. Verificar si alguien murió
    if vida_monstruo <= 0:
        print("\n ¡VICTORIA! ¡Derrotaste al monstruo! ")
    elif vida_jugador <= 0:
        print("\n GAME OVER. El monstruo te derrotó. ")

    turno = turno + 1

    # Prevenir bucles infinitos (máximo 50 turnos)
    if turno > 50:
        print("¡Empate! Demasiados turnos.")
        break

print("\n========== FIN DEL JUEGO ==========")

# =================================================================
# JUEGO 3: JUGADOR VS MONSTRUO (combate por turnos)
# =================================================================

import random

# =================================================================
# FUNCIONES DEL JUEGO
# =================================================================

# PIKACHU
def conseguir_ataque_pikachu():
    return random.randint(12, 15)

def curar_pikachu(vida_actual):
    heal_amount = random.randint(10, 20)
    new_vida = vida_actual + heal_amount
    if new_vida > 100: # Asumiendo que la vida máxima de Pikachu es 100
        new_vida = 100
    print(f"Usaste kit medico. Curaste {heal_amount} PV.")
    return new_vida

# MEATHOW
def conseguir_ataque_meatwho():
    return random.randint(15, 20)

def curar_meathow(vida_actual):
    heal_amount = random.randint(5, 10)
    new_vida = vida_actual + heal_amount
    if new_vida > 100: # Asumiendo que la vida máxima de Meatwho es 100
        new_vida = 100
    print(f"Meatwho se regenera {heal_amount} PV.")
    return new_vida

def vida_baja(vida_meatwho_actual):
    # Asumiendo que la vida máxima inicial de Meatwho es 100
    return vida_meatwho_actual <= 20 # Activa si la vida es <= 20%

# ACCIONES
def atacar_meatwho(vida_meatwho_actual, ataque_pikachu_efectivo):
    vida_meatwho_actual -= ataque_pikachu_efectivo
    print(f"Atacaste! Daño: {ataque_pikachu_efectivo}. Vida del Meatwho: {vida_meatwho_actual}")
    return vida_meatwho_actual

def atacar_pikachu(vida_pikachu_actual, ataque_meatwho_efectivo):
    vida_pikachu_actual -= ataque_meatwho_efectivo
    print(f"Te atacaron! Daño: {ataque_meatwho_efectivo}. Vida de Pikachu: {vida_pikachu_actual}")
    return vida_pikachu_actual

# =================================================================
# JUEGO PRINCIPAL
# =================================================================

# Vidas iniciales
vida_pikachu = 100
vida_meatwho = 100

# Contador de turnos
turno = 1

print("BATALLA: SIMULADOR POKEMON")
print('Vida inicial del Pikachu:', vida_pikachu)
print('Vida inicial del Meatwho: ', vida_meatwho)


# Bucle principal: el juego continúa mientras ambos tengan vida
while vida_pikachu > 0 and vida_meatwho > 0:

    print(f"\n========== TURNO {turno} ==========")
    print(f"Vida Pikachu: {vida_pikachu}")
    print(f"Vida Meatwho: {vida_meatwho}")

    # 1. El jugador elige una acción
    eleccion = input('¿Qué querés hacer? (atacar / curar): ').lower()

    # 2. Generar ataques aleatorios para este turno
    ataque_pikachu_base = conseguir_ataque_pikachu()
    ataque_meatwho_base = conseguir_ataque_meatwho()

    # Aplicar bonus de Meatwho por vida baja y regeneración antes de las acciones del jugador
    ataque_meatwho_effective = ataque_meatwho_base
    if vida_baja(vida_meatwho):
        print("¡Meatwho está en apuros y se enoja!")
        ataque_meatwho_effective *= 2 # Duplica el ataque
        vida_meatwho = curar_meathow(vida_meatwho) # Meatwho se regenera

    print(f"Ataque base de Pikachu: {ataque_pikachu_base}")
    print(f"Ataque de Meatwho (efectivo): {ataque_meatwho_effective}")

    # 3. Acción del jugador y respuesta de Meatwho
    if eleccion == 'atacar':
        vida_meatwho = atacar_meatwho(vida_meatwho, ataque_pikachu_base)
        # Meatwho ataca a Pikachu si sigue vivo
        if vida_meatwho > 0:
            vida_pikachu = atacar_pikachu(vida_pikachu, ataque_meatwho_effective)

    elif eleccion == 'curar':
        vida_pikachu = curar_pikachu(vida_pikachu) # Pikachu se cura
        # Meatwho NO ataca a Pikachu mientras se cura

    else: # Opción inválida
        print("Opción inválida. Pierdes la oportunidad de actuar y recibes el ataque!")
        vida_pikachu = atacar_pikachu(vida_pikachu, ataque_meatwho_effective)

    # 4. Verificar si alguien murió al final del turno
    if vida_meatwho <= 0:
        print("\n¡VICTORIA! ¡Derrotaste al Meatwho!")
        break
    elif vida_pikachu <= 0:
        print("\nGAME OVER. El Meatwho te derrotó.")
        break

    turno += 1
    if turno > 50:
        print("\n¡Empate! Demasiados turnos.")
        break

print("\n========== FIN DEL JUEGO ==========")
#======================================================CONTRASEÑA===========================================================

import string
#string.digit
#string.letter
#string.ascii_letter
#string.punctuation

"hola"
"1212341143"
"@@@@//////"
