import threading
import time
import subprocess
# ================================================================
# MODULO THREADING - EXPLICACION COMPLETA Y EJEMPLOS
# ================================================================
# QUE ES THREADING?
# threading es un modulo de Python que permite ejecutar varias funciones
# al mismo tiempo (concurrentemente). En lugar de ejecutar una funcion,
# esperar a que termine, y luego ejecutar la siguiente, los hilos permiten
# que varias funciones avancen "al mismo tiempo".
#
# ANALOGIA: Imagina que tenes que cocinar, lavar la ropa y limpiar la casa.
# Si haces todo en orden, tardas mucho. Si pones la ropa en el lavarropas,
# mientras tanto cocinas, y mientras la ropa se lava, limpias, aprovechas
# el tiempo. Eso es threading: tareas que se ejecutan en paralelo.
#
# DIFERENCIA ENTRE HILOS Y PROCESOS:
# - Hilos (threads): Comparten la misma memoria. Son mas ligeros.
#   Se usan para tareas que no consumen mucha CPU (como esperar respuestas
#   de red, leer archivos, etc.).
# - Procesos: Tienen su propia memoria. Son mas pesados.
#   Se usan para tareas que consumen mucha CPU (como calculos pesados).
#
# IMPORTANTE: En Python, los hilos no ejecutan codigo Python en paralelo
# real debido al GIL (Global Interpreter Lock), pero son utiles para
# tareas de E/S (esperar datos, archivos, redes).
#
# METODOS PRINCIPALES DE THREAD:
# - Thread(target=funcion, args=(arg1,)) -> Crea un hilo que ejecutara
#   funcion con los argumentos dados.
# - .start() -> Inicia el hilo. La funcion comienza a ejecutarse.
# - .join() -> Espera a que el hilo termine. El programa principal se
#   bloquea hasta que el hilo termina.
# - .is_alive() -> Devuelve True si el hilo aun esta ejecutandose,
#   False si ya termino.
# - .name -> Nombre del hilo (puedes asignarle uno).
# - .daemon -> Si es True, el hilo se cierra cuando el programa principal
#   termina (no espera a que termine).

def tarea():
    print('Hola')

def tarea1():
    for i in range(5):
        print('Hola, que hace?')
        time.sleep(i)  # Duerme i segundos (0, 1, 2, 3, 4)

def tarea2():
    for i in range(5):
        print("Marcos")
        time.sleep(i)  # Duerme i segundos (0, 1, 2, 3, 4)

def tarea3(nombre):
    for i in range(5):
        print(nombre)
        time.sleep(i)  # Duerme i segundos (0, 1, 2, 3, 4)

# ================================================================
# CREAR LOS HILOS
# ================================================================

# Creamos un objeto Thread que ejecutara la funcion tarea1
hilo1 = threading.Thread(target = tarea1)

# Creamos un objeto Thread que ejecutara la funcion tarea2
hilo2 = threading.Thread(target = tarea2)

# Creamos un objeto Thread que ejecutara la funcion tarea3
# El argumento args es una TUPLA. Si solo hay un argumento, hay que poner una coma al final
hilo3 = threading.Thread(target = tarea3, args = ('Dante',))

# ================================================================
# COMANDOS IMPORTANTES DE THREADING
# ================================================================
# .start()  -> Inicia el hilo (la funcion empieza a ejecutarse)
# .join()   -> Espera a que el hilo termine (bloquea el programa hasta que termine)
# .is_alive() -> Devuelve True si el hilo sigue corriendo, False si ya termino
# ================================================================

print("...INICIANDO HILOS...")

# Inicia los tres hilos. Se ejecutan en paralelo (mas o menos)
hilo1.start()  # Arranca tarea1
hilo2.start()  # Arranca tarea2
hilo3.start()  # Arranca tarea3 con argumento "Dante"

# Esperar a que todos los hilos terminen
# El programa principal se queda bloqueado aqui hasta que cada hilo termine
hilo1.join()  # Espera a que hilo1 termine
hilo2.join()  # Espera a que hilo2 termine
hilo3.join()  # Espera a que hilo3 termine

print("TODOS LOS HILOS TERMINARON.")

# ================================================================
# EJEMPLO DE .is_alive() (para saber si un hilo sigue corriendo)
# ================================================================

# Preguntamos si hilo1 sigue vivo
if hilo1.is_alive():
    print("hilo1 sigue corriendo")
else:
    print("hilo1 ya termino")

# ============================================================================================================
# EXPLICACION ADICIONAL: DAEMON THREADS (HILOS DEMONIO) , ESTO NO LO EXPLICO QLE PROFESOR PERO ES INTERESANTE
# ============================================================================================================
# Si un hilo es daemon (daemon=True), el programa principal no espera
# a que termine. Se cierra junto con el programa.
# Ejemplo:
def tarea_larga():
    time.sleep(5)
    print("Termine (pero no se mostrara si el hilo es daemon)")

# hilo_daemon = threading.Thread(target=tarea_larga, daemon=True)
# hilo_daemon.start()
# print("El programa termina sin esperar al hilo daemon")
# Nota: Si ejecutas esto, veras que el programa termina antes de que
# el hilo imprima el mensaje, porque el hilo es daemon.

# ================================================================
# EJEMPLO DE USO REAL: DESCARGAS PARALELAS
# ================================================================
# Imagina que quieres descargar varios archivos al mismo tiempo.
# Sin threading, descargas uno, esperas, descargas el siguiente.
# Con threading, los archivos se descargan en paralelo.
# (Este ejemplo usa la libreria requests, que no esta instalada por defecto)
#
# import requests
# def descargar(url, nombre):
#     respuesta = requests.get(url)
#     with open(nombre, 'wb') as archivo:
#         archivo.write(respuesta.content)
#     print(f"{nombre} descargado")
#
# urls = [
#     ('https://ejemplo.com/archivo1.jpg', 'foto1.jpg'),
#     ('https://ejemplo.com/archivo2.jpg', 'foto2.jpg'),
#     ('https://ejemplo.com/archivo3.jpg', 'foto3.jpg'),
# ]
#
# hilos_descarga = []
# for url, nombre in urls:
#     h = threading.Thread(target=descargar, args=(url, nombre))
#     hilos_descarga.append(h)
#     h.start()
#
# for h in hilos_descarga:
#     h.join()  # Esperar a que todos terminen
#
# print("Todas las descargas completadas")

# ================================================================
# QUE NO HACER CON THREADING
# ================================================================
# 1. No uses threading para tareas que consumen mucha CPU (calculos pesados).
#    Ahi usa multiprocessing.
# 2. No compartas variables entre hilos sin usar locks (puede haber problemas
#    de concurrencia, como condiciones de carrera).
# 3. No asumas que los hilos se ejecutan en orden. El orden es impredecible.
#    El sistema operativo decide cual hilo ejecuta en cada momento.
# 4. Ten cuidado con el GIL (Global Interpreter Lock): en Python, los hilos
#    no ejecutan codigo Python en paralelo real. Para tareas de CPU,
#    usa multiprocessing.

# ================================================================
# EJEMPLO DE LOCK PARA EVITAR CONDICIONES DE CARRERA
# ================================================================
# Cuando varios hilos acceden a una variable compartida, puede haber
# problemas. Un lock asegura que solo un hilo acceda a la vez.
#
# import threading
# lock = threading.Lock()
# contador = 0
#
# def incrementar():
#     global contador
#     for _ in range(1000):
#         with lock:   # Adquiere el lock antes de modificar
#             contador += 1
#
# hilos = [threading.Thread(target=incrementar) for _ in range(10)]
# for h in hilos: h.start()
# for h in hilos: h.join()
# print(contador)  # Siempre sera 10000 (10 * 1000)
# ================================================================
# TAREA:vamos a juntar el timer, threading, subprocess, nos deplegue
#  un menu que nos permita abrir que pagina abrir(POO16.py). 
# que cada tantos segundos me de un contador que me diga que cierre todo.
# ================================================================
# FUNCION PARA ABRIR LOS PROGRAMAS DE PAGINAS WEBS THREADING
# =================================================================

def abrir_google():#Abre Google en Firefox y devuelve el objeto del proceso.
    lista_procesos = []
    for i in range(5): # aca lo repite 5
       google =subprocess.Popen(["firefox", "https://www.google.com"])
       lista_procesos.append(google)
       time.sleep(0.5) # cada medio segundo dice cerrar ventana
       print('Cerrar ventana')
    return lista_procesos
def abrir_youtube():# Abre YouTube en Firefox y devuelve el objeto del proceso.
    lista_procesos = []
    for i in range(5):
        youtube = subprocess.Popen(["firefox", "https://www.youtube.com"])
        lista_procesos.append(youtube)
        time.sleep(5)
        print('Cerrar pagina')
    return lista_procesos

def abrir_steam():# Abre Steam (la tienda) en Firefox y devuelve el objeto del proceso.
    lista_procesos = []
    for i in range(5):
        steam = subprocess.Popen(["firefox", "https://store.steampowered.com"])
        lista_procesos.append(steam)
        time.sleep(5)
        print('Cerrar pagina')
    return lista_procesos

# Verifico si siguen abierto
def esta_abierto(proceso):#Verifica si un proceso sigue ejecutandose.poll() devuelve None si el proceso ya termino,o un codigo de salida si sigue vivo.
    return proceso.poll() is None
def cerrar_todas(procesos):# Cierra todos los procesos de la lista.
    for proceso in procesos:
        proceso.kill()
    print("Todas las ventanas cerradas.")
# ================================================================
# FUNCION QUE SE EJECUTA EN UN HILO PARA ABRIR Y LUEGO CERRAR
# ================================================================

def abrir_y_cerrar_automatico(funcion_abrir, tiempo_espera=5):# Abre las ventanas usando la funcion que se pasa como parametro,espera 'tiempo_espera' segundos, y luego las cierra.
    procesos = funcion_abrir()  # Abre las ventanas
    print(f"Esperando {tiempo_espera} segundos antes de cerrar...") # aca para mostrar el tiempo 
    time.sleep(tiempo_espera)   # Espera los segundos indicados
    cerrar_todas(procesos)      # Las cierra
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
    op = int(input('Selecciona una opcion numerica:'))
# ============================================================
# OPCION 1: ABRIR GOOGLE
# ============================================================
    if op == 1:
        print('Seleccionaste la opcion 1: Abrir Google')
        hilo4 = threading.Thread(target=abrir_y_cerrar_automatico, args=(abrir_google, 5))# Guardo el proceso en una variable para hacerlo un poco mas simple y no andar poniendo a cada rato la variable
        hilo4.start() # El hilo corre en segundo plano, el menu sigue disponible
        print("Google se esta abriendo (5 ventanas). Se cerraran en 5 segundos.")# No esperamos al hilo para que el menu siga funcionando
# ============================================================
# OPCION 2: ABRIR YOUTUBE
# ============================================================
    elif op == 2:
        print('Seleccionaste la opción 2: Abrir YouTube')
        hilo5 = threading.Thread(target=abrir_y_cerrar_automatico, args=(abrir_youtube, 5))
        hilo5.start()
        print("Youtube se esta abriendo (5 ventanas). Se cerraran en 5 segundos.")
# ============================================================
# OPCION 3: ABRIR STEAM
# ============================================================
    elif op == 3:
        print("Seleccionaste la opcion 3: Abrir Steam")
        hilo6 = threading.Thread(target=abrir_y_cerrar_automatico, args=(abrir_steam, 5))
        hilo6.start()
        print("Steam se esta abriendo (5 ventanas). Se cerraran en 5 segundos.")
    elif op == 4:
        print("¡Hasta luego! Gracias por usar el programa.")
        break
    else:
        print("Opcion invalida. Elegi un numero del 1 al 4.")
        continue
# ================================================================
# FIN DEL PROGRAMA
# ================================================================
print("=" * 30)
print("   PROGRAMA FINALIZADO")
print("=" * 30)
#Ahora una funcionabilidad para que se cierre cada 5 segundos y despues cada 5 segundos se abra, que abra otos programas al mismo tiempo, identificar los subproceso activos y eliminarlos (esto para el martes)
