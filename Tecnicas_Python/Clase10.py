# ============================================
# MÉTODOS DE LISTAS EN PYTHON
# ============================================

# append() - Agrega un elemento al final de la lista
lista = [1, 2, 3]
lista.append(4)
print(lista)  # [1, 2, 3, 4]

# insert() - Inserta un elemento en una posición específica
# Sintaxis: insert(posición, elemento)
lista = [1, 2, 3]
lista.insert(1, 'hola')
print(lista)  # [1, 'hola', 2, 3]

# pop() - Elimina el último elemento (o el de la posición que le indiques)
lista = [1, 2, 3, 4]
lista.pop()
print(lista)  # [1, 2, 3]
# Con posición: lista.pop(1) elimina el elemento en la posición 1

# remove() - Elimina el primer elemento que coincida con el valor
lista = [1, 'jorge', 2, 'jorge']
lista.remove('jorge')
print(lista)  # [1, 2, 'jorge']

# sort() - Ordena la lista de menor a mayor
lista = [4, 2, 7, 1, 5]
lista.sort()
print(lista)  # [1, 2, 4, 5, 7]

# sort(reverse=True) - Ordena de mayor a menor
lista = [4, 2, 7, 1, 5]
lista.sort(reverse=True)
print(lista)  # [7, 5, 4, 2, 1]

# reverse() - Da vuelta la lista (invierte el orden)
lista = [0, 1, 2, 3, 4]
lista.reverse()
print(lista)  # [4, 3, 2, 1, 0]

# clear() - Vacía la lista por completo
lista = [1, 2, 3, 4]
lista.clear()
print(lista)  # []

# index() - Devuelve la posición de un valor
lista = [10, 20, 30, 40]
posicion = lista.index(30)
print(posicion)  # 2

# count() - Cuenta cuántas veces aparece un valor
lista = [1, 2, 1, 3, 1, 4]
cantidad = lista.count(1)
print(cantidad)  # 3

# ============================================
# MÉTODOS DE STRINGS EN PYTHON
# ============================================

# isdigit() - Verifica si todos los caracteres son números
texto = "12345"
print(texto.isdigit())  # True
texto2 = "123abc"
print(texto2.isdigit())  # False

# isalpha() - Verifica si todos los caracteres son letras
texto = "hola"
print(texto.isalpha())  # True
texto2 = "hola123"
print(texto2.isalpha())  # False

# isalnum() - Verifica si son letras o números (alfanuméricos)
texto = "hola123"
print(texto.isalnum())  # True
texto2 = "hola 123"
print(texto2.isalnum())  # False (tiene espacio)

# isupper() - Verifica si todo está en mayúsculas
texto = "HOLA"
print(texto.isupper())  # True
texto2 = "Hola"
print(texto2.isupper())  # False

# islower() - Verifica si todo está en minúsculas
texto = "hola"
print(texto.islower())  # True
texto2 = "Hola"
print(texto2.islower())  # False

# isspace() - Verifica si todos los caracteres son espacios
texto = "   "
print(texto.isspace())  # True
texto2 = " hola "
print(texto2.isspace())  # False

# istitle() - Verifica si está en formato título (primera letra de cada palabra en mayúscula)
texto = "Hola Mundo"
print(texto.istitle())  # True
texto2 = "Hola mundo"
print(texto2.istitle())  # False

# Usuario y contraseña correctos (los que ya están guardados)
user_correcto = 'Nahuel'
clave_correcto = 'ExactasUBA1960'

# Contador de intentos fallidos
intentos = 0

# Bucle infinito que se rompe con break
while True:
    
    # Muestro el menú
    print('Registrese primero y luego logueese')
    print('1.Registrarse')
    print('2.Entrar')
    op = int(input('Ingrese operacion: '))
    
    # OPCIÓN 1: REGISTRARSE
    if op == 1:
        clave = input('Ingrese clave: ')
        # Verifico que la clave tenga solo letras/números y empiece con mayúscula
        if clave.isalnum() and clave.istitle():
            print('Clave correcta')
            # NOTA: Acá tendrías que guardar la clave en algún lado
        else:
            print('Clave incorrecta')
            intentos += 1  # Sumo un intento fallido
    
    # OPCIÓN 2: ENTRAR (LOGIN)
    elif op == 2:
        usuario = input('Ingrese el usuario: ')
        password = input('Ingrese la contrasena: ')
        
        # Verifico si el usuario y contraseña coinciden con los correctos
        if usuario == user_correcto and password == clave_correcto:
            print('Datos correctos. Sesion iniciada')
            break  # Termino el bucle porque ya se logueó
        else:
            print('Datos incorrectos. Intentelo de nuevo')
            intentos += 1  # Sumo un intento fallido
    
    # OPCIÓN INVÁLIDA (no es 1 ni 2)
    else:
        print('Opcion invalida. Siga intentando')
        intentos += 1  # Sumo un intento fallido
    
    # Después de cada error, verifico si ya llegó a 3 intentos
    if intentos == 3:
        print('Muchos intentos. Sesion bloqueada')
        break  # Bloqueo la sesión