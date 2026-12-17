import tkinter as tk
from tkinter import messagebox

# ==========================================
#          BUSQUEDA SECUENCIAL
# ==========================================

ventana = tk.Tk()
ventana.title("BUSQUEDA SECUENCIAL")
ventana.geometry("1000x700")
ventana.config(bg="#101827")
ventana.resizable(False, False)

FONDO = "#101827"
PANEL = "#1D2A3D"
AZUL = "#2196F3"
VERDE = "#00C853"
ROJO = "#FF5252"
BLANCO = "#FFFFFF"
AMARILLO = "#FFD740"
GRIS = "#8293A8"

numeros = []
dato = 0
indice = 0
iteracion = 0
encontrado = False
etiquetas = []
animacion_iniciada = False


# ==========================================
# LIMPIAR VENTANA
# ==========================================

def limpiar():
    for widget in ventana.winfo_children():
        widget.destroy()


# ==========================================
# MENU PRINCIPAL
# ==========================================

def menu_inicio():

    limpiar()

    marco = tk.Frame(ventana, bg=FONDO)
    marco.pack(expand=True)

    tk.Label(
        marco,
        text="🔎",
        font=("Arial", 65),
        bg=FONDO,
        fg=AMARILLO
    ).pack(pady=10)

    tk.Label(
        marco,
        text="BUSQUEDA SECUENCIAL",
        font=("Arial", 30, "bold"),
        bg=FONDO,
        fg=BLANCO
    ).pack(pady=10)

    tk.Label(
        marco,
        text="SIMULADOR DE ALGORITMOS",
        font=("Arial", 14, "bold"),
        bg=FONDO,
        fg=AZUL
    ).pack()

    tk.Label(
        marco,
        text="Recorre un arreglo elemento por elemento hasta encontrar el dato.",
        font=("Arial", 12),
        bg=FONDO,
        fg=GRIS
    ).pack(pady=20)

    tk.Button(
        marco,
        text="▶  INICIAR SIMULADOR",
        font=("Arial", 15, "bold"),
        bg=AZUL,
        fg=BLANCO,
        width=27,
        height=2,
        bd=0,
        cursor="hand2",
        command=menu_datos
    ).pack(pady=15)

    tk.Button(
        marco,
        text="SALIR",
        font=("Arial", 11, "bold"),
        bg="#34445A",
        fg=BLANCO,
        width=15,
        bd=0,
        cursor="hand2",
        command=ventana.destroy
    ).pack(pady=10)


# ==========================================
# MENU DE INGRESO DE DATOS
# ==========================================

def menu_datos():

    limpiar()

    tk.Label(
        ventana,
        text="BUSQUEDA SECUENCIAL",
        font=("Arial", 27, "bold"),
        bg=FONDO,
        fg=BLANCO
    ).pack(pady=25)

    panel = tk.Frame(
        ventana,
        bg=PANEL,
        padx=35,
        pady=25
    )
    panel.pack(pady=15)

    tk.Label(
        panel,
        text="CONFIGURAR BUSQUEDA",
        font=("Arial", 18, "bold"),
        bg=PANEL,
        fg=AZUL
    ).pack(pady=10)

    tk.Label(
        panel,
        text="Ingrese los numeros separados por comas:",
        font=("Arial", 12),
        bg=PANEL,
        fg=BLANCO
    ).pack(pady=8)

    entrada_numeros = tk.Entry(
        panel,
        font=("Arial", 15),
        width=40,
        justify="center"
    )
    entrada_numeros.pack(pady=10)

    entrada_numeros.insert(0, "64, 25, 12, 22, 11")

    tk.Label(
        panel,
        text="Numero que desea buscar:",
        font=("Arial", 12),
        bg=PANEL,
        fg=BLANCO
    ).pack(pady=8)

    entrada_dato = tk.Entry(
        panel,
        font=("Arial", 15),
        width=20,
        justify="center"
    )
    entrada_dato.pack(pady=10)

    entrada_dato.insert(0, "12")

    def comenzar():

        global numeros, dato, indice
        global iteracion, encontrado, animacion_iniciada

        try:

            numeros = [
                int(x.strip())
                for x in entrada_numeros.get().split(",")
            ]

            if len(numeros) == 0 or len(numeros) > 77:
                raise ValueError

            dato = int(entrada_dato.get())

            indice = 0
            iteracion = 0
            encontrado = False
            animacion_iniciada = False

            simulacion()

        except ValueError:

            messagebox.showerror(
                "ERROR",
                "Ingrese numeros enteros validos.\nMaximo 77 elementos."
            )

    tk.Button(
        panel,
        text="▶  COMENZAR BUSQUEDA",
        font=("Arial", 13, "bold"),
        bg=VERDE,
        fg=BLANCO,
        width=27,
        height=2,
        bd=0,
        cursor="hand2",
        command=comenzar
    ).pack(pady=20)

    tk.Button(
        ventana,
        text="VOLVER AL INICIO",
        font=("Arial", 10, "bold"),
        bg="#34445A",
        fg=BLANCO,
        bd=0,
        command=menu_inicio
    ).pack(pady=10)


# ==========================================
# VENTANA DE SIMULACION
# ==========================================

def simulacion():

    limpiar()

    global etiquetas
    etiquetas = []

    tk.Label(
        ventana,
        text="BUSQUEDA SECUENCIAL",
        font=("Arial", 24, "bold"),
        bg=FONDO,
        fg=BLANCO
    ).pack(pady=10)

    tk.Label(
        ventana,
        text="DATO A BUSCAR: " + str(dato),
        font=("Arial", 16, "bold"),
        bg=FONDO,
        fg=AMARILLO
    ).pack(pady=5)

    panel = tk.Frame(
        ventana,
        bg=PANEL,
        padx=10,
        pady=10
    )
    panel.pack(fill="x", padx=20, pady=10)

    tk.Label(
        panel,
        text="ARREGLO DE ELEMENTOS",
        font=("Arial", 14, "bold"),
        bg=PANEL,
        fg=BLANCO
    ).pack(pady=5)

    contenedor = tk.Frame(panel, bg=PANEL)
    contenedor.pack()

    for i, numero in enumerate(numeros):

        columna = tk.Frame(contenedor, bg=PANEL)
        columna.pack(side="left", padx=4)

        celda = tk.Frame(
            columna,
            bg="#34445A",
            width=65,
            height=60,
            highlightbackground=GRIS,
            highlightthickness=1
        )
        celda.pack()
        celda.pack_propagate(False)

        tk.Label(
            celda,
            text=str(numero),
            font=("Arial", 16, "bold"),
            bg="#34445A",
            fg=BLANCO
        ).pack(expand=True)

        tk.Label(
            columna,
            text="Indice " + str(i),
            font=("Arial", 9),
            bg=PANEL,
            fg=GRIS
        ).pack(pady=4)

        etiquetas.append(celda)

    # INDICADORES

    indicadores = tk.Frame(ventana, bg=FONDO)
    indicadores.pack(pady=10)

    global texto_indice, texto_iteracion, texto_estado

    texto_indice = tk.Label(
        indicadores,
        text="INDICE: -",
        font=("Arial", 13, "bold"),
        bg=PANEL,
        fg=AZUL,
        width=17,
        pady=10
    )
    texto_indice.grid(row=0, column=0, padx=8)

    texto_iteracion = tk.Label(
        indicadores,
        text="ITERACION: 0",
        font=("Arial", 13, "bold"),
        bg=PANEL,
        fg=AMARILLO,
        width=17,
        pady=10
    )
    texto_iteracion.grid(row=0, column=1, padx=8)

    texto_estado = tk.Label(
        ventana,
        text="LISTO PARA INICIAR LA BUSQUEDA",
        font=("Arial", 13, "bold"),
        bg=FONDO,
        fg=BLANCO
    )
    texto_estado.pack(pady=8)

    # PRUEBA DE ESCRITORIO

    tk.Label(
        ventana,
        text="PRUEBA DE ESCRITORIO",
        font=("Arial", 13, "bold"),
        bg=FONDO,
        fg=AZUL
    ).pack(pady=5)

    global tabla

    tabla = tk.Text(
        ventana,
        height=9,
        width=100,
        bg="#0B1220",
        fg=BLANCO,
        font=("Consolas", 10),
        bd=0
    )
    tabla.pack(pady=5, padx=15)

    tabla.insert(
        "end",
        "ITERACION     INDICE     ELEMENTO     COMPARACION       RESULTADO\n"
    )

    tabla.insert(
        "end",
        "-" * 85 + "\n"
    )

    # BOTONES

    botones = tk.Frame(ventana, bg=FONDO)
    botones.pack(pady=12)

    tk.Button(
        botones,
        text="▶ INICIAR SIMULACION",
        font=("Arial", 11, "bold"),
        bg=VERDE,
        fg=BLANCO,
        width=22,
        bd=0,
        command=iniciar_animacion
    ).grid(row=0, column=0, padx=8)

    tk.Button(
        botones,
        text="NUEVA BUSQUEDA",
        font=("Arial", 11, "bold"),
        bg=AZUL,
        fg=BLANCO,
        width=20,
        bd=0,
        command=menu_datos
    ).grid(row=0, column=1, padx=8)

    tk.Button(
        botones,
        text="INICIO",
        font=("Arial", 11, "bold"),
        bg="#34445A",
        fg=BLANCO,
        width=12,
        bd=0,
        command=menu_inicio
    ).grid(row=0, column=2, padx=8)


# ==========================================
# INICIAR ANIMACION
# ==========================================

def iniciar_animacion():

    global indice, iteracion, encontrado
    global animacion_iniciada

    if animacion_iniciada:
        return

    animacion_iniciada = True

    indice = 0
    iteracion = 0
    encontrado = False

    tabla.delete("1.0", "end")

    tabla.insert(
        "end",
        "ITERACION     INDICE     ELEMENTO     COMPARACION       RESULTADO\n"
    )

    tabla.insert("end", "-" * 85 + "\n")

    for celda in etiquetas:

        celda.config(bg="#34445A")

        for elemento in celda.winfo_children():
            elemento.config(bg="#34445A", fg=BLANCO)

    texto_indice.config(text="INDICE: -")
    texto_iteracion.config(text="ITERACION: 0")

    texto_estado.config(
        text="INICIANDO RECORRIDO DEL ARREGLO...",
        fg=AMARILLO
    )

    recorrer()


# ==========================================
# RECORRER ARREGLO
# ==========================================

def recorrer():

    global indice, iteracion, encontrado

    if indice < len(numeros):

        iteracion += 1

        texto_indice.config(text="INDICE: " + str(indice))
        texto_iteracion.config(text="ITERACION: " + str(iteracion))

        celda = etiquetas[indice]

        celda.config(bg=AMARILLO)

        for elemento in celda.winfo_children():
            elemento.config(bg=AMARILLO, fg="#101827")

        texto_estado.config(
            text="COMPARANDO " + str(dato) + " CON " + str(numeros[indice]),
            fg=AMARILLO
        )

        if dato == numeros[indice]:

            encontrado = True

            tabla.insert(
                "end",
                f"{iteracion:<14}{indice:<11}{numeros[indice]:<14}"
                f"{dato} == {numeros[indice]}       ENCONTRADO\n"
            )

            celda.config(bg=VERDE)

            for elemento in celda.winfo_children():
                elemento.config(bg=VERDE, fg=BLANCO)

            texto_estado.config(
                text="¡ELEMENTO ENCONTRADO!",
                fg=VERDE
            )

            ventana.after(1000, resultado_final)

        else:

            tabla.insert(
                "end",
                f"{iteracion:<14}{indice:<11}{numeros[indice]:<14}"
                f"{dato} != {numeros[indice]}       NO COINCIDE\n"
            )

            for elemento in celda.winfo_children():
                elemento.config(bg=ROJO, fg=BLANCO)

            indice += 1

            ventana.after(900, recorrer)

    else:

        encontrado = False

        texto_estado.config(
            text="RECORRIDO COMPLETO: NO SE ENCONTRO EL ELEMENTO",
            fg=ROJO
        )

        ventana.after(1000, resultado_final)


# ==========================================
# RESULTADO FINAL
# ==========================================

def resultado_final():

    resultado = tk.Toplevel(ventana)
    resultado.title("RESULTADO FINAL")
    resultado.geometry("520x470")
    resultado.config(bg=FONDO)
    resultado.resizable(False, False)

    if encontrado:

        color = VERDE
        simbolo = "✓"
        titulo = "¡BUSQUEDA EXITOSA!"
        mensaje = "El numero fue encontrado en el arreglo."
        indice_final = numeros.index(dato)

    else:

        color = ROJO
        simbolo = "✕"
        titulo = "ELEMENTO NO ENCONTRADO"
        mensaje = "El numero buscado no existe en el arreglo."
        indice_final = "No existe"

    tk.Label(
        resultado,
        text=simbolo,
        font=("Arial", 65, "bold"),
        bg=FONDO,
        fg=color
    ).pack(pady=5)

    tk.Label(
        resultado,
        text=titulo,
        font=("Arial", 21, "bold"),
        bg=FONDO,
        fg=color
    ).pack(pady=5)

    tk.Label(
        resultado,
        text=mensaje,
        font=("Arial", 11),
        bg=FONDO,
        fg=BLANCO
    ).pack(pady=8)

    panel = tk.Frame(
        resultado,
        bg=PANEL,
        padx=20,
        pady=15
    )
    panel.pack(pady=12, padx=20, fill="x")

    tk.Label(
        panel,
        text="NUMERO BUSCADO: " + str(dato),
        font=("Arial", 12, "bold"),
        bg=PANEL,
        fg=BLANCO
    ).pack(pady=5)

    tk.Label(
        panel,
        text="INDICE: " + str(indice_final),
        font=("Arial", 12, "bold"),
        bg=PANEL,
        fg=AZUL
    ).pack(pady=5)

    tk.Label(
        panel,
        text="ITERACIONES: " + str(iteracion),
        font=("Arial", 12, "bold"),
        bg=PANEL,
        fg=AMARILLO
    ).pack(pady=5)

    tk.Label(
        panel,
        text="ELEMENTOS RECORRIDOS: "
        + str(iteracion) + " / " + str(len(numeros)),
        font=("Arial", 11),
        bg=PANEL,
        fg=BLANCO
    ).pack(pady=5)

    tk.Button(
        resultado,
        text="CERRAR RESULTADO",
        font=("Arial", 11, "bold"),
        bg=AZUL,
        fg=BLANCO,
        width=22,
        bd=0,
        command=resultado.destroy
    ).pack(pady=15)


# ==========================================
# EJECUTAR PROGRAMA
# ==========================================

menu_inicio()

ventana.mainloop()























