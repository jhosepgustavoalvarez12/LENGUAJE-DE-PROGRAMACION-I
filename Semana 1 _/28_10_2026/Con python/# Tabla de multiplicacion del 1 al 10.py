# Tabla de multiplicacion del 1 al 10

n = int(input("Ingrese un numero entero: "))

for i in range(1, 11):
    multiplicacion = n * i
    print(n, "x", i, "=", multiplicacion)