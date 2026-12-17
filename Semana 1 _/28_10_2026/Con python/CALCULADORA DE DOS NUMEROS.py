import tkinter as tk
from tkinter import messagebox

# Variables
numero1 = None
operacion = None
nuevo_numero = False

# Crear ventana
ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("320x430")
ventana.resizable(False, False)

# Pantalla
pantalla = tk.Entry(
    ventana, font=("Arial", 22),
    justify="right", state="readonly"
)
pantalla.grid(row=0, column=0, columnspan=4,
              padx=10, pady=15, ipady=10, sticky="nsew")


def mostrar(texto):
    pantalla.config(state="normal")
    pantalla.delete(0, tk.END)
    pantalla.insert(0, texto)
    pantalla.config(state="readonly")


def obtener_pantalla():
    return pantalla.get()


# Ingresar numeros
def ingresar_numero(numero):
    global nuevo_numero

    actual = obtener_pantalla()

    if nuevo_numero:
        mostrar(str(numero))
        nuevo_numero = False
    elif actual == "0" or actual == "Error":
        mostrar(str(numero))
    else:
        mostrar(actual + str(numero))


# Seleccionar operacion
def seleccionar_operacion(op):
    global numero1, operacion, nuevo_numero

    try:
        numero1 = float(obtener_pantalla())
        operacion = op
        nuevo_numero = True
    except ValueError:
        pass


# Calcular resultado
def calcular():
    global numero1, operacion, nuevo_numero

    try:
        numero2 = float(obtener_pantalla())

        if operacion == "+":
            resultado = numero1 + numero2
        elif operacion == "-":
            resultado = numero1 - numero2
        elif operacion == "*":
            resultado = numero1 * numero2
        elif operacion == "/":
            if numero2 == 0:
                messagebox.showerror(
                    "Error", "No se puede dividir entre cero"
                )
                return
            resultado = numero1 / numero2
        else:
            return

        if resultado == int(resultado):
            resultado = int(resultado)

        mostrar(str(resultado))
        numero1 = resultado
        operacion = None
        nuevo_numero = True

    except ValueError:
        mostrar("Error")


# Limpiar pantalla
def limpiar():
    global numero1, operacion, nuevo_numero

    numero1 = None
    operacion = None
    nuevo_numero = False
    mostrar("0")


# Botones numericos
numeros = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2),
    ("0", 4, 0)
]

for texto, fila, columna in numeros:
    tk.Button(
        ventana, text=texto, font=("Arial", 16),
        command=lambda n=texto: ingresar_numero(n)
    ).grid(row=fila, column=columna,
           padx=4, pady=4, sticky="nsew")


# Botones de operaciones
operaciones = [
    ("+", "+", 1),
    ("-", "-", 2),
    ("×", "*", 3),
    ("÷", "/", 4)
]

for texto, op, fila in operaciones:
    tk.Button(
        ventana, text=texto, font=("Arial", 16),
        command=lambda o=op: seleccionar_operacion(o)
    ).grid(row=fila, column=3,
           padx=4, pady=4, sticky="nsew")


# Boton decimal
tk.Button(
    ventana, text=".", font=("Arial", 16),
    command=lambda: ingresar_decimal()
).grid(row=4, column=1, padx=4, pady=4, sticky="nsew")


def ingresar_decimal():
    global nuevo_numero

    actual = obtener_pantalla()

    if nuevo_numero:
        mostrar("0.")
        nuevo_numero = False
    elif "." not in actual:
        mostrar(actual + ".")


# Boton igual
tk.Button(
    ventana, text="=", font=("Arial", 16, "bold"),
    bg="lightgreen", command=calcular
).grid(row=5, column=0, columnspan=2,
       padx=4, pady=4, sticky="nsew")


# Boton limpiar
tk.Button(
    ventana, text="C", font=("Arial", 16, "bold"),
    bg="tomato", command=limpiar
).grid(row=5, column=2, columnspan=2,
       padx=4, pady=4, sticky="nsew")


# Ajustar botones
for fila in range(1, 6):
    ventana.grid_rowconfigure(fila, weight=1)

for columna in range(4):
    ventana.grid_columnconfigure(columna, weight=1)

ventana.mainloop()
