# ================================================================
# MODULO SUBPROCESS - Abrir programas desde Python
# ================================================================
# subprocess permite ejecutar comandos del sistema operativo
# desde Python. Es como si estuvieras escribiendo en la terminal,
# pero desde tu código.

import subprocess
import time  # Lo agrego para pausas (opcional)

# ================================================================
# TEORIA IMPORTANTE
# ================================================================
# 
# ¿Que diferencia hay entre subprocess.run() y subprocess.Popen()?
# 
# - run(): se ejecuta UNA VEZ y espera a que termine.
#          Es como "abrir y esperar a que se cierre".
#          Ejemplo: subprocess.run(["firefox"])
# 
# - Popen(): abre el programa y SIGUE EJECUTÁNDOSE en segundo plano.
#            Es como "abrir y olvidarte, pero podés controlarlo".
#            Ejemplo: pan = subprocess.Popen(["firefox"])
#            Después podés hacer: pan.kill(), pan.wait(), pan.poll()
# 
# ¿Que se puede hacer con Popen?
# - kill(): mata el proceso (lo cierra forzosamente)
# - terminate(): pide que termine el proceso (mas amable)
# - wait(): espera a que el proceso termine solo
# - poll(): pregunta si el proceso sigue vivo (None = muerto, código = vivo)
# ================================================================

# ================================================================
# FUNCIONES: Abrir paginas web en Firefox
# ================================================================
# Cada funcion devuelve un objeto Popen para poder controlarlo
# después (cerrarlo, verificar si sigue abierto, etc.)

def abrir_google():#Abre Google en Firefox y devuelve el objeto del proceso.
    # Popen abre el programa y devuelve un objeto que podemos controlar
    return subprocess.Popen(["firefox", "https://www.google.com"])

def abrir_youtube():# Abre YouTube en Firefox y devuelve el objeto del proceso.
    return subprocess.Popen(["firefox", "https://www.youtube.com"])

def abrir_steam():# Abre Steam (la tienda) en Firefox y devuelve el objeto del proceso.
    return subprocess.Popen(["firefox", "https://store.steampowered.com"])

# ================================================================
# FUNCION: Verificar si un proceso sigue abierto
# ================================================================

def esta_abierto(proceso):#Verifica si un proceso sigue ejecutandose.poll() devuelve None si el proceso ya termino,o un codigo de salida si sigue vivo.
    return proceso.poll() is None

# ================================================================
# MENU PRINCIPAL
# ================================================================

while True:
    print("=" * 30)
    print(" ABRIR PROGRAMAS")
    print("=" * 30)
    print("1. Abrir Google")
    print("2. Abrir YouTube")
    print("3. Abrir Steam")
    print("4. Salir")
    print("=" * 30)
    
    # Pido la opcion al usuario (con manejo de errores por si escribe letras)
    op = int(input('Selecciona una opción numerica: '))   
    # ============================================================
    # OPCION 1: ABRIR GOOGLE
    # ============================================================
    if op == 1:
        print('Seleccionaste la opcion 1: Abrir Google')
        g = abrir_google()  # Guardo el proceso en una variable para hacerlo un poco mas simple y no andar poniendo a cada rato la variable
        print('Google se abrio en Firefox.')
        print('El proceso se ejecuta en segundo plano')
        # Submenu para controlar el proceso
        print('1. Cerrar Google (kill)')
        print('2. Verificar si Google sigue abierto')
        print('3. Volver al menu principal')
        subop = int(input('Elegi una opción:'))
        if subop == 1:
            g.kill()  # Mata el proceso (lo cierra forzosamente)
            print('Google cerrado correctamente (kill).')
        elif subop == 2:
            if esta_abierto(g):
                print('Google SEGUIR ABIERTO.')
            else:
                print('Google ESTA CERRADO.')
        elif subop == 3:
            print(' Volviendo al menu...')
            continue
        else:
            print('Opcion invalida.')
    # ============================================================
    # OPCION 2: ABRIR YOUTUBE
    # ============================================================
    elif op == 2:
        print('Seleccionaste la opción 2: Abrir YouTube')
        y = abrir_youtube()
        print('YouTube se abrio en Firefox.')
        print('El proceso se ejecuta en segundo plano')  
        print('1. Cerrar YouTube (kill)')
        print('2. Verificar si YouTube sigue abierto')
        print('3. Volver al menú principal')
        subop = int(input(" Elegi una opción: "))
        if subop == 1:
            y.kill()
            print("YouTube cerrado correctamente (kill).")
        elif subop == 2:
            if esta_abierto(y):
                print("YouTube SEGUIR ABIERTO.")
            else:
                print("YouTube ESTA CERRADO.")
        elif subop == 3:
            print("Volviendo al menu...")
            continue
        else:
            print(" Opcion invalida.")
    # ============================================================
    # OPCION 3: ABRIR STEAM
    # ============================================================
    elif op == 3:
        print("Seleccionaste la opción 3: Abrir Steam")
        s = abrir_steam()
        print("Steam se abrio en Firefox.")
        print("El proceso se ejecuta en segundo plano")
        print("1. Cerrar Steam (kill)")
        print("2. Verificar si Steam sigue abierto")
        print("3. Volver al menu principal")
        subop = int(input("Elegi una opción: "))
        
        if subop == 1:
            s.kill()
            print("Steam cerrado correctamente (kill).")
        elif subop == 2:
            if esta_abierto(s):
                print("Steam SEGUIR ABIERTO.")
            else:
                print("Steam ESTA CERRADO.")
        elif subop == 3:
            print("Volviendo al menu...")
            continue
        else:
            print(" Opcion invalida.")    
    elif op == 4:
        print("¡Hasta luego! Gracias por usar el programa.")
        break     
    else:
        print("Opcion invalida. Elegi un numero del 1 al 4.")
        continue 
# ================================================================
# FIN DEL PROGRAMA
# ================================================================
print("\n" + "=" * 30)
print("   PROGRAMA FINALIZADO")
print("=" * 30)