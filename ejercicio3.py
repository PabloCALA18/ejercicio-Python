# 3. Escribe un programa que realice operaciones
# aritméticas simples, como suma, resta, 
# multiplicación y división, utilizando 
# números enteros y flotantes.

a = int(input("Ingresa un número "))
b = int(input("Ingresa otro número "))

print("Si operación es 1 SUMA, Si operación es 2 MULTIPLICA, Si operación es 3 RESTA, Si operación es 4 DIVIDE")
operacion = int(input("Selecciona una operación "))

if operacion == 1:
    print(a+b)

elif operacion == 2:
    print(a*b)

elif operacion == 3:
    print(a-b)

elif operacion == 4:
    print(a/b)


