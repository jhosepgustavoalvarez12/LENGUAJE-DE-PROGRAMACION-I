#Ordenamientos variado

import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText


# =====================================================
# 1. METODO DE ORDENAMIENTO POR SELECCION
# =====================================================

def seleccion(a):

    n = len(a)

    for i in range(n - 1):

        menor = i

        yield (
            f"PASADA {i + 1}\n"
            f"Se inicia buscando el menor desde la posicion {i}.\n"
            f"Menor actual: {a[menor]}",
            a.copy(), [menor]
        )

        for j in range(i + 1, n):

            yield (
                f"Comparacion: A[{j}] = {a[j]} con "
                f"A[{menor}] = {a[menor]}.\n",
                a.copy(), [j, menor]
            )

            if a[j] < a[menor]:

                menor = j

                yield (
                    f"Se encontro un nuevo menor: {a[menor]}.\n"
                    f"Posicion del menor: {menor}",
                    a.copy(), [menor]
                )

        if menor != i:

            a[i], a[menor] = a[menor], a[i]

            yield (
                f"INTERCAMBIO:\n"
                f"Se intercambia {a[menor]} con {a[i]}.\n"
                f"El menor queda en la posicion {i}.",
                a.copy(), [i, menor]
            )

        else:

            yield (
                f"No se necesita intercambio.\n"
                f"{a[i]} ya esta en su posicion.",
                a.copy(), [i]
            )

    yield (
        "METODO DE SELECCION FINALIZADO.",
        a.copy(), []
    )


# =====================================================
# 2. METODO DE ORDENAMIENTO BURBUJA
# =====================================================

def burbuja(a):

    n = len(a)

    for i in range(n - 1):

        intercambio = False

        yield (
            f"PASADA {i + 1}\n"
            f"Se comienza a comparar elementos consecutivos.",
            a.copy(), []
        )

        for j in range(n - i - 1):

            yield (
                f"Comparacion:\n"
                f"A[{j}] = {a[j]} con A[{j+1}] = {a[j+1]}",
                a.copy(), [j, j + 1]
            )

            if a[j] > a[j + 1]:

                a[j], a[j + 1] = a[j + 1], a[j]

                intercambio = True

                yield (
                    f"INTERCAMBIO:\n"
                    f"Se cambia {a[j+1]} por {a[j]}.\n"
                    f"El elemento mayor avanza hacia la derecha.",
                    a.copy(), [j, j + 1]
                )

            else:

                yield (
                    f"No se intercambian los elementos.\n"
                    f"{a[j]} es menor o igual que {a[j+1]}.",
                    a.copy(), [j, j + 1]
                )

        if not intercambio:
            break

        yield (
            f"Finaliza la pasada {i + 1}.\n"
            f"El elemento mayor queda ubicado al final.",
            a.copy(), []
        )

    yield (
        "METODO BURBUJA FINALIZADO.",
        a.copy(), []
    )


# =====================================================
# 3. METODO DE ORDENAMIENTO POR INSERCION
# =====================================================

def insercion(a):

    n = len(a)

    for i in range(1, n):

        aux = a[i]
        j = i - 1

        yield (
            f"PASADA {i}\n"
            f"Elemento seleccionado: {aux}.\n"
            f"Se compara con los elementos anteriores.",
            a.copy(), [i]
        )

        while j >= 0:

            yield (
                f"Comparacion:\n"
                f"A[{j}] = {a[j]} con auxiliar = {aux}.",
                a.copy(), [j, j + 1]
            )

            if a[j] > aux:

                a[j + 1] = a[j]

                yield (
                    f"DESPLAZAMIENTO:\n"
                    f"El elemento {a[j]} se desplaza "
                    f"a la posicion {j+1}.",
                    a.copy(), [j, j + 1]
                )

                j -= 1

            else:
                break

        a[j + 1] = aux

        yield (
            f"INSERCION:\n"
            f"El valor {aux} se inserta en la posicion {j+1}.",
            a.copy(), [j + 1]
        )

    yield (
        "METODO INSERCION FINALIZADO.",
        a.copy(), []
    )


# =====================================================
# 4. METODO SHELL (INSERCION CON INCREMENTO)
# =====================================================

def shell(a):

    n = len(a)
    salto = n // 2

    while salto > 0:

        yield (
            f"NUEVO INCREMENTO: {salto}\n"
            f"Se comparan elementos separados por {salto} posiciones.",
            a.copy(), []
        )

        for i in range(salto, n):

            aux = a[i]
            j = i

            yield (
                f"Elemento seleccionado: {aux}.\n"
                f"Posicion actual: {i}.\n"
                f"Incremento: {salto}.",
                a.copy(), [i]
            )

            while j >= salto:

                yield (
                    f"Comparacion:\n"
                    f"A[{j-salto}] = {a[j-salto]} "
                    f"con auxiliar = {aux}.",
                    a.copy(), [j - salto, j]
                )

                if a[j - salto] > aux:

                    a[j] = a[j - salto]

                    yield (
                        f"DESPLAZAMIENTO:\n"
                        f"{a[j]} se mueve a la posicion {j}.",
                        a.copy(), [j - salto, j]
                    )

                    j -= salto

                else:
                    break

            a[j] = aux

            yield (
                f"INSERCION:\n"
                f"El valor {aux} se coloca en la posicion {j}.",
                a.copy(), [j]
            )

        salto //= 2

    yield (
        "METODO SHELL FINALIZADO.",
        a.copy(), []
    )


# =====================================================
# 5. METODO QUICK SORT
# PIVOTE AL FINAL - METODO LOMUTO
# =====================================================

def quickSort(a, inicio, fin):

    if inicio < fin:

        pivote = a[fin]
        i = inicio - 1

        yield (
            f"QUICK SORT\n"
            f"Subarreglo: desde {inicio} hasta {fin}.\n"
            f"Pivote elegido: {pivote}.\n"
            f"i comienza en {i}.",
            a.copy(), [fin]
        )

        for j in range(inicio, fin):

            yield (
                f"Comparacion:\n"
                f"A[{j}] = {a[j]} con pivote = {pivote}.\n"
                f"i = {i}, j = {j}.",
                a.copy(), [j, fin]
            )

            if a[j] <= pivote:

                i += 1

                if i != j:

                    a[i], a[j] = a[j], a[i]

                    yield (
                        f"INTERCAMBIO:\n"
                        f"Se intercambian A[{i}] y A[{j}].\n"
                        f"Valores: {a[i]} y {a[j]}.\n"
                        f"i = {i}.",
                        a.copy(), [i, j, fin]
                    )

                else:

                    yield (
                        f"El elemento {a[j]} ya esta en su lugar.\n"
                        f"Se incrementa i = {i}.",
                        a.copy(), [i, fin]
                    )

            else:

                yield (
                    f"{a[j]} es mayor que el pivote.\n"
                    f"No se realiza intercambio.",
                    a.copy(), [j, fin]
                )

        posicion = i + 1

        a[posicion], a[fin] = a[fin], a[posicion]

        yield (
            f"UBICACION DEL PIVOTE:\n"
            f"P = i + 1 = {posicion}.\n"
            f"El pivote {pivote} se coloca en su posicion definitiva.",
            a.copy(), [posicion]
        )

        yield from quickSort(a, inicio, posicion - 1)
        yield from quickSort(a, posicion + 1, fin)

    else:

        if inicio == fin:

            yield (
                f"Subarreglo con un solo elemento: {a[inicio]}.\n"
                f"Ya esta ordenado.",
                a.copy(), [inicio]
            )


# =====================================================
# 6. INTERFAZ GRAFICA
# =====================================================

class OrdenamientoApp:

    def __init__(self, ventana):

        self.ventana = ventana

        self.ventana.title(
            "SIMULADOR DE METODOS DE ORDENAMIENTO"
        )

        self.ventana.geometry("1150x760")
        self.ventana.minsize(900, 650)
        self.ventana.configure(bg="#EAF0F6")

        self.original = [64, 25, 12, 22, 11]
        self.datos = self.original.copy()

        self.simulacion = None
        self.animando = False
        self.terminado = True
        self.paso = 0
        self.after_id = None

        self.velocidad = tk.IntVar(value=700)

        self.crear_interfaz()
        self.dibujar_barras(self.datos)


    # =================================================
    # CREAR INTERFAZ
    # =================================================

    def crear_interfaz(self):

        titulo = tk.Label(
            self.ventana,
            text="SIMULADOR DE METODOS DE ORDENAMIENTO",
            font=("Arial", 20, "bold"),
            bg="#17365D",
            fg="white",
            pady=15
        )

        titulo.pack(fill="x")

        # PANEL SUPERIOR

        panel = tk.Frame(
            self.ventana,
            bg="#EAF0F6",
            pady=10
        )

        panel.pack(fill="x", padx=15)

        tk.Label(
            panel,
            text="Seleccionar metodo:",
            font=("Arial", 11, "bold"),
            bg="#EAF0F6"
        ).pack(side="left", padx=5)

        self.metodo = ttk.Combobox(
            panel,
            values=[
                "Ordenamiento por Seleccion",
                "Ordenamiento Burbuja",
                "Ordenamiento por Insercion",
                "Ordenamiento Shell",
                "Ordenamiento Quick Sort"
            ],
            state="readonly",
            width=32,
            font=("Arial", 10)
        )

        self.metodo.current(0)
        self.metodo.pack(side="left", padx=5)

        tk.Label(
            panel,
            text="Numeros:",
            font=("Arial", 11, "bold"),
            bg="#EAF0F6"
        ).pack(side="left", padx=5)

        self.entrada = tk.Entry(
            panel,
            font=("Arial", 11),
            width=25
        )

        self.entrada.insert(0, "64, 25, 12, 22, 11")
        self.entrada.pack(side="left", padx=5)

        # PANEL DE BOTONES

        botones = tk.Frame(
            self.ventana,
            bg="#EAF0F6",
            pady=10
        )

        botones.pack(fill="x", padx=15)

        self.boton_iniciar = tk.Button(
            botones,
            text="▶ INICIAR SIMULACION",
            command=self.iniciar,
            bg="#17365D",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12
        )

        self.boton_iniciar.pack(side="left", padx=5)

        self.boton_pausa = tk.Button(
            botones,
            text="⏸ PAUSAR",
            command=self.pausar,
            bg="#D99A27",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12,
            state="disabled"
        )

        self.boton_pausa.pack(side="left", padx=5)

        self.boton_reiniciar = tk.Button(
            botones,
            text="↻ REINICIAR",
            command=self.reiniciar,
            bg="#B65C36",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12
        )

        self.boton_reiniciar.pack(side="left", padx=5)

        tk.Label(
            botones,
            text="Velocidad (ms):",
            font=("Arial", 10, "bold"),
            bg="#EAF0F6"
        ).pack(side="left", padx=5)

        tk.Scale(
            botones,
            from_=100,
            to=1500,
            orient="horizontal",
            variable=self.velocidad,
            bg="#EAF0F6",
            length=150
        ).pack(side="left")

        # ESTADO

        self.estado = tk.Label(
            self.ventana,
            text="LISTO PARA INICIAR",
            font=("Arial", 11, "bold"),
            bg="#D5E3F1",
            fg="#17365D",
            pady=8
        )

        self.estado.pack(fill="x", padx=15, pady=5)

        # AREA DE GRAFICOS

        tk.Label(
            self.ventana,
            text="REPRESENTACION GRAFICA DE LOS DATOS",
            font=("Arial", 13, "bold"),
            bg="#EAF0F6"
        ).pack(pady=5)

        self.canvas = tk.Canvas(
            self.ventana,
            bg="white",
            height=250,
            highlightthickness=1,
            highlightbackground="#AAB7C4"
        )

        self.canvas.pack(
            fill="both",
            expand=False,
            padx=15,
            pady=5
        )

        # PRUEBA DE ESCRITORIO

        tk.Label(
            self.ventana,
            text="PRUEBA DE ESCRITORIO - SEGUIMIENTO DE CADA PASO",
            font=("Arial", 13, "bold"),
            bg="#EAF0F6"
        ).pack(pady=5)

        self.registro = ScrolledText(
            self.ventana,
            height=13,
            font=("Consolas", 10),
            bg="#17212B",
            fg="#D8E6F3",
            insertbackground="white",
            wrap="word"
        )

        self.registro.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=5
        )

        self.registro.insert(
            "end",
            "Bienvenido al simulador.\n"
            "1. Seleccione un metodo de ordenamiento.\n"
            "2. Ingrese los numeros que desea ordenar.\n"
            "3. Presione INICIAR SIMULACION.\n"
        )

        self.registro.config(state="disabled")


    # =================================================
    # DIBUJAR BARRAS VERTICALES
    # =================================================

    def dibujar_barras(self, arreglo, resaltados=None):

        self.canvas.delete("all")

        if resaltados is None:
            resaltados = []

        ancho = self.canvas.winfo_width()

        if ancho < 100:
            ancho = 1000

        alto = 250

        n = len(arreglo)

        if n == 0:
            return

        maximo = max(arreglo)
        minimo = min(arreglo)

        rango = maximo - minimo

        if rango == 0:
            rango = 1

        margen = 35
        espacio = (ancho - 2 * margen) / n

        base = alto - 35

        for i, valor in enumerate(arreglo):

            x1 = margen + i * espacio + 5
            x2 = margen + (i + 1) * espacio - 5

            altura = 170 * (valor - minimo + rango * 0.08) / (
                rango + rango * 0.08
            )

            y1 = base - altura
            y2 = base

            if i in resaltados:
                color = "#E58A32"
            else:
                color = "#3984CE"

            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="#17365D",
                width=2
            )

            self.canvas.create_text(
                (x1 + x2) / 2,
                y1 - 12,
                text=str(valor),
                font=("Arial", 10, "bold"),
                fill="#17365D"
            )

            self.canvas.create_text(
                (x1 + x2) / 2,
                base + 15,
                text=str(i),
                font=("Arial", 9),
                fill="black"
            )

        self.canvas.create_line(
            margen,
            base,
            ancho - margen,
            base,
            fill="black",
            width=2
        )


    # =================================================
    # INICIAR SIMULACION
    # =================================================

    def iniciar(self):

        if self.animando:
            return

        try:

            texto = self.entrada.get().replace(",", " ")

            valores = [
                int(x) for x in texto.split()
            ]

            if len(valores) < 1 or len(valores) > 100:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Error",
                "Ingrese entre 1 y 100 numeros enteros."
            )

            return

        self.cancelar_temporizador()

        self.original = valores.copy()
        self.datos = valores.copy()

        self.paso = 0
        self.terminado = False

        opcion = self.metodo.current()

        if opcion == 0:

            self.simulacion = seleccion(self.datos)

        elif opcion == 1:

            self.simulacion = burbuja(self.datos)

        elif opcion == 2:

            self.simulacion = insercion(self.datos)

        elif opcion == 3:

            self.simulacion = shell(self.datos)

        elif opcion == 4:

            self.simulacion = quickSort(
                self.datos, 0, len(self.datos) - 1
            )

        self.registro.config(state="normal")
        self.registro.delete("1.0", "end")

        self.registro.insert(
            "end",
            "========================================\n"
            "INICIO DE LA PRUEBA DE ESCRITORIO\n"
            "========================================\n"
            f"Metodo: {self.metodo.get()}\n"
            f"Datos originales: {self.datos}\n"
            "========================================\n"
        )

        self.registro.config(state="disabled")

        self.animando = True

        self.boton_iniciar.config(state="disabled")
        self.boton_pausa.config(
            state="normal",
            text="⏸ PAUSAR"
        )

        self.estado.config(
            text="ANIMACION EN EJECUCION..."
        )

        self.dibujar_barras(self.datos)

        self.siguiente()


    # =================================================
    # ANIMACION AUTOMATICA
    # =================================================

    def siguiente(self):

        self.after_id = None

        if not self.animando or self.terminado:
            return

        try:

            mensaje, arreglo, resaltados = next(
                self.simulacion
            )

            self.paso += 1

            self.dibujar_barras(
                arreglo,
                resaltados
            )

            self.registro.config(state="normal")

            self.registro.insert(
                "end",
                f"\n\n========== PASO {self.paso} ==========\n"
                + mensaje
                + f"\nArreglo actual: {arreglo}\n"
            )

            self.registro.see("end")
            self.registro.config(state="disabled")

            self.estado.config(
                text=f"ANIMANDO | PASO {self.paso}"
            )

            self.after_id = self.ventana.after(
                self.velocidad.get(),
                self.siguiente
            )

        except StopIteration:

            self.terminado = True
            self.animando = False

            self.boton_iniciar.config(state="normal")

            self.boton_pausa.config(
                state="disabled",
                text="⏸ PAUSAR"
            )

            self.dibujar_barras(self.datos)

            self.registro.config(state="normal")

            self.registro.insert(
                "end",
                "\n\n========================================\n"
                "ORDENAMIENTO COMPLETADO\n"
                "========================================\n"
                f"Datos originales: {self.original}\n"
                f"Resultado final: {self.datos}\n"
                "========================================\n"
            )

            self.registro.see("end")
            self.registro.config(state="disabled")

            self.estado.config(
                text="ORDENAMIENTO FINALIZADO CORRECTAMENTE."
            )


    # =================================================
    # PAUSAR Y CONTINUAR
    # =================================================

    def pausar(self):

        if self.terminado:
            return

        if self.animando:

            self.animando = False
            self.cancelar_temporizador()

            self.boton_pausa.config(
                text="▶ CONTINUAR"
            )

            self.estado.config(
                text="ANIMACION PAUSADA."
            )

        else:

            self.animando = True

            self.boton_pausa.config(
                text="⏸ PAUSAR"
            )

            self.estado.config(
                text="ANIMACION EN EJECUCION..."
            )

            self.siguiente()


    # =================================================
    # CANCELAR TEMPORIZADOR
    # =================================================

    def cancelar_temporizador(self):

        if self.after_id is not None:

            try:
                self.ventana.after_cancel(self.after_id)
            except tk.TclError:
                pass

            self.after_id = None


    # =================================================
    # REINICIAR
    # =================================================

    def reiniciar(self):

        self.cancelar_temporizador()

        self.animando = False
        self.terminado = True

        self.simulacion = None
        self.paso = 0

        self.datos = self.original.copy()

        self.dibujar_barras(self.datos)

        self.registro.config(state="normal")

        self.registro.delete("1.0", "end")

        self.registro.insert(
            "end",
            "SIMULACION REINICIADA\n"
            "========================================\n"
            "Presione INICIAR SIMULACION para comenzar.\n"
        )

        self.registro.config(state="disabled")

        self.boton_iniciar.config(state="normal")

        self.boton_pausa.config(
            state="disabled",
            text="⏸ PAUSAR"
        )

        self.estado.config(
            text="LISTO PARA UNA NUEVA SIMULACION."
        )


# =====================================================
# PROGRAMA PRINCIPAL
# =====================================================

if __name__ == "__main__":

    ventana = tk.Tk()

    aplicacion = OrdenamientoApp(ventana)

    ventana.mainloop()
