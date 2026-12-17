import tkinter as tk
from tkinter import messagebox

# Variables globales
numeros = []
pasos = []
posicion = 0

# Funcion para ordenar por insercion
def ordenar_insercion(datos):

    lista = datos.copy()
    pasos = []

    for i in range(1, 5):

        aux = lista[i]
        j = i - 1

        pasos.append({
            "lista": lista.copy(),
            "i": i,
            "j": j,
            "aux": aux,
            "mensaje": "Seleccionar el numero " + str(aux),
            "tipo": "pasada"
        })

        while j >= 0:

            if lista[j] > aux:

                pasos.append({
                    "lista": lista.copy(),
                    "i": i,
                    "j": j,
                    "aux": aux,
                    "mensaje": str(lista[j]) + " > " + str(aux)
                               + " : SI, desplazar",
                    "tipo": "comparacion"
                })

                lista[j + 1] = lista[j]

                pasos.append({
                    "lista": lista.copy(),
                    "i": i,
                    "j": j,
                    "aux": aux,
                    "mensaje": "Desplazamiento: " + str(lista[j + 1]),
                    "tipo": "desplazamiento"
                })

                j -= 1

            else:

                pasos.append({
                    "lista": lista.copy(),
                    "i": i,
                    "j": j,
                    "aux": aux,
                    "mensaje": str(lista[j]) + " > " + str(aux)
                               + " : NO, termina desplazamiento",
                    "tipo": "comparacion"
                })

                break

        lista[j + 1] = aux

        pasos.append({
            "lista": lista.copy(),
            "i": i,
            "j": j,
            "aux": aux,
            "mensaje": "Insertar " + str(aux) +
                       " en la posicion " + str(j + 1),
            "tipo": "insercion"
        })

    return lista, pasos

# Funcion para dibujar las barras verticales
def dibujar_barras(datos, comparar=None):

    lienzo.delete("all")

    ancho = 580
    alto = 280
    base = 150

    maximo = max([abs(n) for n in datos] + [1])
    escala = 110 / maximo

    lienzo.create_line(
        20, base, ancho - 20, base,
        fill="gray", width=2
    )

    for i in range(5):

        x1 = 45 + i * 105
        x2 = x1 + 55

        altura = datos[i] * escala

        if comparar is not None and i in comparar:
            color = "#F59E0B"
        else:
            color = "#2878D0"

        if altura >= 0:
            y1 = base - altura
            y2 = base
            texto_y = y1 - 12
        else:
            y1 = base
            y2 = base - altura
            texto_y = y2 + 12

        lienzo.create_rectangle(
            x1, y1, x2, y2,
            fill=color,
            outline="black"
        )

        lienzo.create_text(
            (x1 + x2) / 2,
            texto_y,
            text=str(datos[i]),
            font=("Arial", 11, "bold")
        )

        lienzo.create_text(
            (x1 + x2) / 2,
            265,
            text="Pos " + str(i),
            font=("Arial", 9)
        )

# Funcion para iniciar la simulacion
def iniciar():

    global numeros, pasos, posicion

    try:

        numeros = []

        for entrada in entradas:
            numeros.append(int(entrada.get()))

        posicion = 0

        resultado, pasos = ordenar_insercion(numeros)

        texto.delete("1.0", tk.END)

        texto.insert(tk.END, "PRUEBA DE ESCRITORIO\n")
        texto.insert(tk.END, "Datos iniciales: " + str(numeros) + "\n")

        dibujar_barras(numeros)

        boton_iniciar.config(state="disabled")
        boton_siguiente.config(state="normal")

        etiqueta.config(
            text="Simulacion preparada. Presione SIGUIENTE."
        )

    except ValueError:

        messagebox.showerror(
            "Error",
            "Ingrese los 5 numeros enteros."
        )

# Funcion para avanzar en la simulacion
def siguiente():

    global posicion

    if posicion < len(pasos):

        paso = pasos[posicion]

        lista = paso["lista"]
        i = paso["i"]
        j = paso["j"]
        aux = paso["aux"]
        tipo = paso["tipo"]

        # Determinar las barras que se resaltaran
        comparar = None

        if tipo in ["comparacion", "desplazamiento"]:
            comparar = [j, j + 1]

        elif tipo == "insercion":
            comparar = [j + 1]

        elif tipo == "pasada":
            comparar = [i]

        dibujar_barras(lista, comparar)

        if tipo == "pasada":

            texto.insert(
                tk.END,
                "\nPASADA " + str(i) + "\n"
            )

            texto.insert(
                tk.END,
                "i = " + str(i) +
                " | aux = " + str(aux) + "\n"
            )

        elif tipo == "comparacion":

            texto.insert(
                tk.END,
                "j = " + str(j) + " | " +
                paso["mensaje"] + "\n"
            )

        elif tipo == "desplazamiento":

            texto.insert(
                tk.END,
                paso["mensaje"] + "\n"
            )

            texto.insert(
                tk.END,
                "Arreglo: " + str(lista) + "\n"
            )

        elif tipo == "insercion":

            texto.insert(
                tk.END,
                paso["mensaje"] + "\n"
            )

            texto.insert(
                tk.END,
                "Resultado de la pasada: " +
                str(lista) + "\n"
            )

        texto.see(tk.END)

        etiqueta.config(
            text="PASADA " + str(i) +
            " | " + paso["mensaje"]
        )

        posicion += 1

    else:

        resultado = pasos[-1]["lista"]

        dibujar_barras(resultado)

        texto.insert(tk.END, "\nRESULTADO FINAL:\n")
        texto.insert(tk.END, str(resultado) + "\n")

        etiqueta.config(text="ORDENAMIENTO FINALIZADO")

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

ventana.title("Ordenamiento por Insercion")
ventana.geometry("720x750")
ventana.config(bg="#E8EEF5")

# Titulo principal
tk.Label(
    ventana,
    text="METODO DE ORDENAMIENTO POR INSERCION",
    font=("Arial", 17, "bold"),
    bg="#E8EEF5",
    fg="#183153"
).pack(pady=15)

# Entrada de numeros
tk.Label(
    ventana,
    text="Ingrese 5 numeros enteros:",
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
marco_botones.pack(pady=12)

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
    font=("Arial", 11, "bold"),
    bg="#E8EEF5",
    fg="#183153"
)

etiqueta.pack(pady=8)

# Grafico de barras verticales
tk.Label(
    ventana,
    text="REPRESENTACION GRAFICA",
    font=("Arial", 12, "bold"),
    bg="#E8EEF5"
).pack()

lienzo = tk.Canvas(
    ventana,
    width=580,
    height=280,
    bg="white"
)

lienzo.pack(pady=8)

# Prueba de escritorio
tk.Label(
    ventana,
    text="PRUEBA DE ESCRITORIO",
    font=("Arial", 12, "bold"),
    bg="#E8EEF5"
).pack(pady=5)

texto = tk.Text(
    ventana,
    width=82,
    height=12,
    font=("Consolas", 9),
    bg="white"
)

texto.pack(padx=10, pady=5)

# Ejecutar ventana
ventana.mainloop()