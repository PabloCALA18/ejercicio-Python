# 8.  crearemos un programa que verifica si
# un número ingresado por el usuario es positivo,
# negativo o cero, y también si es un número par o impar.

number = int(input("Ingresa un número: "))

if number % 2 == 0:
    print(f"{number} Es un número par")
else:
    print(f"{number} Es un número impar")

if number > 0:
    print(f"{number} Es un número positivo")
elif number < 0:
    print(f"{number} Es un número negativo")
elif number == 0:
    print(f"{number} Es cero")