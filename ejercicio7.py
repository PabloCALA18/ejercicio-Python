# 7. crear un programa que le pida al usuario
# nombre, edad y ciudad de residencia, realizar
# cálculos basados en la edad, y luego mostrará
# la información en pantalla 
# Pedir al usuario que ingrese su nombre
# Pedir al usuario que ingrese su edad
# Pedir al usuario que ingrese su ciudad de residencia
# Calcular el año de nacimiento
# Saludar al usuario y mostrar la información
# Comprobar si la edad es mayor de 18 años
# Comprobar si la edad es un múltiplo de 5).

nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
ciudad = input("Ingresa tu lugar de residencia: ")

def calculo ():
    año = 2026 - edad
    print(f"Hola {nombre} !! \n Naciste en {año} \n Tenes {edad} años \n Vivis en {ciudad}")
    if edad >= 18:
        print("Sos mayor de edad")
    else:
        print("Sos menor de edad")
    if edad % 5  == 0:
        print("Tu edad es múltiplo de 5")

calculo()