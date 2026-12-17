import tkinter as tk
from tkinter import messagebox

# Variables globales
numeros = []
pasos = []
posicion = 0


# Funcion para ordenar mediante burbuja
def ordenar_burbuja(datos):

    lista = datos.copy()
    pasos = []

    for i in range(4):

        for j in range(4 - i):

            intercambio = False

            if lista[j] > lista[j + 1]:

                aux = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = aux

                intercambio = True

            pasos.append({
                "lista": lista.copy(),
                "i": i,
                "j": j,
                "intercambio": intercambio
            })

    return lista, pasos


# Funcion para dibujar las barras
def dibujar_barras(datos, comparar=None):

    lienzo.delete("all")

    ancho = 550
    alto = 300
    centro = alto // 2

    lienzo.create_line(20, centro, ancho - 20, centro,
                       fill="gray", width=2)

    maximo = max([abs(n) for n in datos] + [1])

    escala = 115 / maximo

    espacio = 90

    for i in range(5):

        x1 = 45 + i * espacio
        x2 = x1 + 55

        altura = datos[i] * escala

        if comparar is not None and i in comparar:
            color = "#F59E0B"
        else:
            color = "#2878D0"

        if altura >= 0:

            y1 = centro - altura
            y2 = centro

        else:

            y1 = centro
            y2 = centro - altura

        lienzo.create_rectangle(
            x1, y1, x2, y2,
            fill=color,
            outline="black",
            width=1
        )

        lienzo.create_text(
            (x1 + x2) / 2,
            y1 - 12 if altura >= 0 else y2 + 12,
            text=str(datos[i]),
            font=("Arial", 11, "bold")
        )

        lienzo.create_text(
            (x1 + x2) / 2,
            alto - 12,
            text=str(i),
            font=("Arial", 10)
        )


# Funcion para iniciar el programa
def iniciar():

    global numeros, pasos, posicion

    try:

        numeros = []

        for entrada in entradas:

            valor = int(entrada.get())
            numeros.append(valor)

        pasos.clear()
        posicion = 0

        resultado, pasos = ordenar_burbuja(numeros)

        dibujar_barras(numeros)

        texto.delete("1.0", tk.END)

        texto.insert(tk.END, "PRUEBA DE ESCRITORIO\n")
        texto.insert(tk.END, "Datos iniciales: " + str(numeros) + "\n\n")

        boton_iniciar.config(state="disabled")
        boton_siguiente.config(state="normal")

        etiqueta.config(text="Simulacion preparada. Presione SIGUIENTE.")

    except ValueError:

        messagebox.showerror(
            "Error",
            "Debe ingresar 5 numeros enteros."
        )


# Funcion para avanzar en la simulacion
def siguiente():

    global posicion

    if posicion < len(pasos):

        paso = pasos[posicion]

        lista = paso["lista"]
        i = paso["i"]
        j = paso["j"]
        intercambio = paso["intercambio"]

        dibujar_barras(lista, [j, j + 1])

        if posicion == 0 or pasos[posicion - 1]["i"] != i:

            texto.insert(tk.END, "\nPASADA " + str(i + 1) + "\n")

        texto.insert(
            tk.END,
            "i = " + str(i) +
            " | j = " + str(j) + "\n"
        )

        if intercambio:

            texto.insert(tk.END, "Si intercambia\n")

        else:

            texto.insert(tk.END, "No intercambia\n")

        texto.insert(tk.END, "Arreglo: " + str(lista) + "\n")

        etiqueta.config(
            text="Pasada " + str(i + 1) +
            " | Comparando posiciones " +
            str(j) + " y " + str(j + 1)
        )

        texto.see(tk.END)

        posicion += 1

    else:

        etiqueta.config(text="ORDENAMIENTO FINALIZADO")

        texto.insert(tk.END, "\nRESULTADO FINAL:\n")
        texto.insert(tk.END, str(pasos[-1]["lista"]) + "\n")

        dibujar_barras(pasos[-1]["lista"])

        boton_siguiente.config(state="disabled")
        boton_iniciar.config(state="normal")


# Funcion para limpiar
def limpiar():

    global numeros, pasos, posicion

    numeros = []
    pasos = []
    posicion = 0

    for entrada in entradas:
        entrada.delete(0, tk.END)

    texto.delete("1.0", tk.END)

    lienzo.delete("all")

    etiqueta.config(text="Ingrese los 5 numeros")

    boton_siguiente.config(state="disabled")
    boton_iniciar.config(state="normal")


# Ventana principal
ventana = tk.Tk()

ventana.title("Metodo Burbuja")
ventana.geometry("700x750")
ventana.config(bg="#E8EEF5")

# Titulo
tk.Label(
    ventana,
    text="ORDENAMIENTO BURBUJA",
    font=("Arial", 20, "bold"),
    bg="#E8EEF5",
    fg="#183153"
).pack(pady=15)


# Entrada de numeros
tk.Label(
    ventana,
    text="Ingrese 5 numeros:",
    font=("Arial", 12, "bold"),
    bg="#E8EEF5"
).pack()

marco = tk.Frame(ventana, bg="#E8EEF5")
marco.pack(pady=10)

entradas = []

for i in range(5):

    entrada = tk.Entry(
        marco,
        width=8,
        font=("Arial", 13),
        justify="center"
    )

    entrada.grid(row=0, column=i, padx=6)

    entradas.append(entrada)


# Botones
marco_botones = tk.Frame(ventana, bg="#E8EEF5")
marco_botones.pack(pady=10)

boton_iniciar = tk.Button(
    marco_botones,
    text="INICIAR",
    width=12,
    bg="#2563EB",
    fg="white",
    font=("Arial", 10, "bold"),
    command=iniciar
)

boton_iniciar.grid(row=0, column=0, padx=5)

boton_siguiente = tk.Button(
    marco_botones,
    text="SIGUIENTE",
    width=12,
    bg="#16A34A",
    fg="white",
    font=("Arial", 10, "bold"),
    command=siguiente,
    state="disabled"
)

boton_siguiente.grid(row=0, column=1, padx=5)

tk.Button(
    marco_botones,
    text="LIMPIAR",
    width=12,
    bg="#DC2626",
    fg="white",
    font=("Arial", 10, "bold"),
    command=limpiar
).grid(row=0, column=2, padx=5)


# Estado de la simulacion
etiqueta = tk.Label(
    ventana,
    text="Ingrese los 5 numeros",
    font=("Arial", 12, "bold"),
    bg="#E8EEF5",
    fg="#183153"
)

etiqueta.pack(pady=10)


# Area de barras verticales
tk.Label(
    ventana,
    text="REPRESENTACION GRAFICA",
    font=("Arial", 12, "bold"),
    bg="#E8EEF5"
).pack()

lienzo = tk.Canvas(
    ventana,
    width=550,
    height=300,
    bg="white"
)

lienzo.pack(pady=10)


# Prueba de escritorio
tk.Label(
    ventana,
    text="PRUEBA DE ESCRITORIO",
    font=("Arial", 12, "bold"),
    bg="#E8EEF5"
).pack(pady=5)

texto = tk.Text(
    ventana,
    width=75,
    height=12,
    font=("Consolas", 10)
)

texto.pack(padx=10, pady=5)

ventana.mainloop()