#Menu
usuario_correcto    = 'Nahu99'
contraseña_correcta = 'ExactasUba98'
while True:
    print('1.Registrarse')
    print('2.Loguearse')
    print('0.Finalizar menu.Adios!')

    elec = int(input('Eliga una de las opciones validas:'))
    if elec == 1:
        nom_usuario = input('Ingrese el usuario')
        contraseña  = input('Ingrese la contraseña')
        if nom_usuario  == usuario_correcto and contraseña == contraseña_correcta:
            print('Datos correctos.Registro completo')
        elif nom_usuario != usuario_correcto and contraseña != contraseña_correcta:
            print('Datos incorrectos. Registro incorrecto') 
            break
    elif elec == 2:
        password   = input('introduzca la contraseña')
        usser_name = input('Introduzca el nombre del usuario')
        if len(usser_name) <6:
            print('Usuario correcto')  
            break
        elif len(password) <12:
            print('La contraseña debe tener 11 caracteres')
        elif password == contraseña_correcta and usser_name == usuario_correcto:
            print('Datos correctos.Acceso concedido')
        else:
            print('Datos incorrectos.Acceso denegado')
    elif elec == 0:
        print('Salir del menu')