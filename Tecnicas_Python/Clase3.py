#WHILE
#While -- mietras que, similar al if, mas manual y una condicion
#while N == 5:
#while N>= 5:
# ----------       
# ----------
# ----------
# ----------
# N + 1   Asi se cumple laa condicion de que yo le pida que siga y no que repita solo un numero, es muy importante no poner esto antes ya que solo repetiria mi variable
# N = N + 1 Aca, lo pongo asi para que se vea que sobreescribi la variable, o sea, se va a repetir. Vuelva a entrar en si mismo.
# print("El resultado de" + str(N))

#Calculadora con WHILE
N = 0 #Pongo una variable bandera
while N<=5:
    operacion = str(input('Ingrese la ooperacion que desea:'))
    if operacion == '+':
        num1 = int(input('Ingrese un numero:'))
        num2 = int(input('Ingrese un numero:'))
        suma = num1 + num2
        print('El resultado de la suma es:',suma )
    elif operacion == '-':
        num1 = int(input('Ingrese un numero:'))
        num2 = int(input('Ingrese un numero:'))
        resta = num2 - num1
        print('El resultado de la resta es:',resta)
        if resta <0:
            print('Elija otro numeros')
    elif operacion == '*':
        num1 = int(input('Ingrese un numero:'))
        num2 = int(input('Ingrese un numero:'))
        multiplicacion = num2*num1
        print('El resultado de la multiplicacion es:',multiplicacion)
    elif operacion == '/':
        num3 = int(input('Ingrese un numero:'))
        num2 = int(input('Ingrese un numero:'))
        division = num2 / num3
        print('El resultado de la division es:',division)
        if num3 == 0:
            print('Tenes un problema.Elegi otro numero que no sea cero.')
            break
#Actidad Logueo
nom_usuario = 'Nahuel'
contraseña = 1234
intentos = 0
while intentos <3:
    usuario = input('Ingrese su usuario')
    password = input('Ingrese su contraseña')
if usuario == nom_usuario and contraseña == password:
    print('Usuario correcto')
    print('Contraseña correcta')
else:
    print('Usuario incorrecto')
    print('Contraseña incorrecta')
    intentos  = intentos + 1
#Actividad : calculadora con while
total = 0
op = ''

while total <3:
    print('1.Suma')
    print('2.Resta')
    print('3.Multiplicacion')
    print('4.Division')

    op = int(input('Ingrese una operacion:'))

    if op == 1:
        numero1 = int(input('Ingrese un numero:'))
        numero2 = int(input('Ingrese un numero:'))
        suma1 = numero1 + numero2
        print('El resultado de la suma es:',suma1)
    elif op == 2:
        numero1 = int(input('Ingrese un numero:'))
        numero2 = int(input('Ingrese un numero:'))
        resta2 = numero2 - numero1
        if resta2<0:
            print('Por favor, ingrese otros numeros.')
        else: 
            print('El resultado de la resta:',resta2)
    elif op == 3:
        numero1 = int(input('Ingrese un numero:'))
        numero2 = int(input('Ingrese un numero:'))
        multiplicacion3 = numero2*numero1
        print('El resultado de la multiplicacion es:',multiplicacion3)
    elif op == 4:
        numero1 = int(input('Ingrese un numero:'))
        numero2 = int(input('Ingrese un numero:'))
        division4 = numero1 / numero2
        if numero2 == 0:
            print('ERROR, NO SE PUEDE DIVIDIR POR CERO')
        else:
            print('EL resultado de la division es:',division4)
    else:
        print('Opcion incorrecta')
        total = total + 1