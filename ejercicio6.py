# 6. Escribe un programa que utilice operadores
# de asignación para realizar operaciones como 
# incrementar o decrementar el valor de una variable.

a = int(input("Ingresa un número "))
b = int(input("Ingresa otro número "))

print("Si queres decrementar ingresa (-)  y si queres incrementar ingrasa (+)")
operacion = input("Selecciona (+/-): ")

if operacion == "+":
    print(a+b)

elif operacion == "-":
    print(a-b)