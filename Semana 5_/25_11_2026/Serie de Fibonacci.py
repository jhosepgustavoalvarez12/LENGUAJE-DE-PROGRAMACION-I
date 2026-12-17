# -*- coding: utf-8 -*-
"""
SERIE DE FIBONACCI
Calcula la serie, muestra dos gráficos (líneas y barras) y una prueba de escritorio.
"""
import tkinter as tk
from tkinter import ttk, messagebox

MAX_TERMINOS = 40
AZUL, NARANJA, OSCURO = "#1769aa", "#e67e22", "#243b6b"


# ------------------------- LÓGICA DE FIBONACCI -------------------------
def calcular_fibonacci(n):
    """Devuelve la serie y las filas de la prueba de escritorio.
    Cada fila: (iteración, a, b, a+b, razón (a+b)/b)."""
    serie = [0, 1][:n]
    a, b = 0, 1
    prueba = []
    for i in range(3, n + 1):          # el término 3 es el primero que se calcula
        nuevo = a + b
        razon = nuevo / b if b else 0
        prueba.append((i, a, b, nuevo, f"{razon:.6f}"))
        serie.append(nuevo)
        a, b = b, nuevo
    return serie, prueba


# ------------------------------ GRÁFICOS ------------------------------
def _ejes(canvas, titulo, xtxt, maximo):
    """Dibuja título, ejes y marcas del eje Y. Devuelve (ancho, margen_izq, x_fin, y_ini, y_fin)."""
    canvas.delete("all")
    ancho = max(canvas.winfo_width(), 420)
    alto = max(canvas.winfo_height(), 230)
    mi, mt, mb = 62, 38, 38
    x_fin, y_fin = ancho - 20, alto - mb
    canvas.create_text(ancho / 2, 16, text=titulo, font=("Arial", 11, "bold"), fill=OSCURO)
    for k in range(5):                  # líneas guía + valores del eje Y
        y = y_fin - k * (y_fin - mt) / 4
        canvas.create_line(mi, y, x_fin, y, fill="#e3e8ef")
        canvas.create_text(mi - 6, y, text=f"{int(maximo * k / 4):,}", anchor="e",
                           font=("Arial", 8), fill="#555")
    canvas.create_line(mi, mt, mi, y_fin, fill="#555", width=2)
    canvas.create_line(mi, y_fin, x_fin, y_fin, fill="#555", width=2)
    canvas.create_text((mi + x_fin) / 2, alto - 10, text=xtxt, font=("Arial", 9), fill="#333")
    return mi, x_fin, mt, y_fin


def _vacio(canvas):
    canvas.create_text(canvas.winfo_width() / 2, canvas.winfo_height() / 2,
                       text="Pulsa CALCULAR para ver el gráfico", font=("Arial", 11), fill="#888")


def dibujar_grafico_lineas(canvas, serie):
    if not serie:
        canvas.delete("all")
        _vacio(canvas)
        return
    maximo = max(max(serie), 1)
    mi, x_fin, mt, y_fin = _ejes(canvas, "CRECIMIENTO DE FIBONACCI", "Posición en la serie", maximo)
    n = len(serie)
    pts = []
    for i, v in enumerate(serie):
        x = (mi + x_fin) / 2 if n == 1 else mi + 15 + i * (x_fin - mi - 30) / (n - 1)
        y = y_fin - (v / maximo) * (y_fin - mt - 10)
        pts.append((x, y))
    if n >= 2:
        canvas.create_line(*[c for p in pts for c in p], fill=AZUL, width=3, smooth=True)
    for i, ((x, y), v) in enumerate(zip(pts, serie)):
        canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill=NARANJA, outline="")
        if n <= 20:
            canvas.create_text(x, y - 12, text=f"{v:,}", font=("Arial", 8), fill="#222")
        if n <= 20 or i % 5 == 0:
            canvas.create_text(x, y_fin + 10, text=str(i + 1), font=("Arial", 8), fill="#555")


def dibujar_grafico_barras(canvas, serie):
    if not serie:
        canvas.delete("all")
        _vacio(canvas)
        return
    maximo = max(max(serie), 1)
    mi, x_fin, mt, y_fin = _ejes(canvas, "VALORES DE LA SERIE", "Término", maximo)
    n = len(serie)
    espacio = (x_fin - mi) / n
    for i, v in enumerate(serie):
        x0 = mi + i * espacio + espacio * 0.15
        x1 = mi + (i + 1) * espacio - espacio * 0.15
        y = y_fin - (v / maximo) * (y_fin - mt - 10)
        canvas.create_rectangle(x0, y, x1, y_fin, fill=AZUL if i % 2 == 0 else NARANJA, outline="")
        if espacio > 34:
            canvas.create_text((x0 + x1) / 2, y - 8, text=f"{v:,}", font=("Arial", 8), fill="#222")
        if espacio > 16 or i % 5 == 0:
            canvas.create_text((x0 + x1) / 2, y_fin + 10, text=str(i + 1), font=("Arial", 8), fill="#555")


# ------------------------------ INTERFAZ ------------------------------
class App:
    def __init__(self, root):
        self.root = root
        self.serie = []
        root.title("Serie de Fibonacci")
        root.geometry("820x640")
        root.minsize(640, 520)
        root.configure(bg="#f4f6fb")

        tk.Label(root, text="SERIE DE FIBONACCI", font=("Arial", 18, "bold"),
                 bg="#f4f6fb", fg=OSCURO).pack(pady=(10, 2))
        tk.Label(root, text="Cada término es la suma de los dos anteriores: 0, 1, 1, 2, 3, 5, 8…",
                 font=("Arial", 10), bg="#f4f6fb", fg="#555").pack()

        top = tk.Frame(root, bg="#f4f6fb")
        top.pack(pady=8)
        tk.Label(top, text=f"¿Cuántos términos? (1–{MAX_TERMINOS}):", font=("Arial", 11),
                 bg="#f4f6fb").pack(side="left", padx=4)
        self.entrada = ttk.Spinbox(top, from_=1, to=MAX_TERMINOS, width=6, font=("Arial", 11))
        self.entrada.set(10)
        self.entrada.pack(side="left", padx=4)
        self.entrada.bind("<Return>", lambda e: self.calcular())
        ttk.Button(top, text="CALCULAR", command=self.calcular).pack(side="left", padx=6)
        ttk.Button(top, text="LIMPIAR", command=self.limpiar).pack(side="left")

        self.resultado = tk.Text(root, height=4, wrap="word", font=("Consolas", 11), bg="white",
                                 relief="solid", bd=1, state="disabled")
        self.resultado.pack(fill="x", padx=14, pady=4)
        self.estado = tk.Label(root, text="", font=("Arial", 10), bg="#f4f6fb", fg=OSCURO)
        self.estado.pack()

        self.nb = ttk.Notebook(root)
        self.nb.pack(fill="both", expand=True, padx=14, pady=8)
        self.c_lin = tk.Canvas(self.nb, bg="white", highlightthickness=0)
        self.c_bar = tk.Canvas(self.nb, bg="white", highlightthickness=0)
        self.nb.add(self.c_lin, text="📈 Líneas")
        self.nb.add(self.c_bar, text="📊 Barras")

        cols = ("Iteración", "a", "b", "a + b", "Razón (a+b)/b")
        fr = tk.Frame(self.nb)
        self.tabla = ttk.Treeview(fr, columns=cols, show="headings")
        for c in cols:
            self.tabla.heading(c, text=c)
            self.tabla.column(c, anchor="center", width=130)
        sb = ttk.Scrollbar(fr, command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tabla.pack(fill="both", expand=True)
        self.nb.add(fr, text="📋 Prueba de escritorio")

        self.c_lin.bind("<Configure>", lambda e: dibujar_grafico_lineas(self.c_lin, self.serie))
        self.c_bar.bind("<Configure>", lambda e: dibujar_grafico_barras(self.c_bar, self.serie))
        self.calcular()

    def leer_n(self):
        try:
            n = int(self.entrada.get())
        except ValueError:
            messagebox.showwarning("Dato inválido", "Escribe un número entero (por ejemplo, 10).")
            return None
        if not 1 <= n <= MAX_TERMINOS:
            messagebox.showwarning("Fuera de rango", f"Ingresa un valor entre 1 y {MAX_TERMINOS}.")
            return None
        return n

    def calcular(self):
        n = self.leer_n()
        if n is None:
            return
        self.serie, prueba = calcular_fibonacci(n)
        self.mostrar_texto(", ".join(f"{v:,}" for v in self.serie))
        self.estado.config(text=f"{n} términos · suma total = {sum(self.serie):,} · último = {self.serie[-1]:,}")
        self.tabla.delete(*self.tabla.get_children())
        if n >= 1:
            self.tabla.insert("", "end", values=("Inicio", 0, 1, "—", "—"))
        for fila in prueba:
            self.tabla.insert("", "end", values=fila)
        dibujar_grafico_lineas(self.c_lin, self.serie)
        dibujar_grafico_barras(self.c_bar, self.serie)

    def limpiar(self):
        self.serie = []
        self.entrada.set(10)
        self.mostrar_texto("")
        self.estado.config(text="")
        self.tabla.delete(*self.tabla.get_children())
        dibujar_grafico_lineas(self.c_lin, [])
        dibujar_grafico_barras(self.c_bar, [])

    def mostrar_texto(self, t):
        self.resultado.config(state="normal")
        self.resultado.delete("1.0", "end")
        self.resultado.insert("1.0", t)
        self.resultado.config(state="disabled")


if __name__ == "__main__":
    ventana = tk.Tk()
    App(ventana)
    ventana.mainloop()
