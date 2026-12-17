"""
Simulador de recursión anidada con prueba de escritorio (Tkinter)

    suma(n) = n                               si n < 10
    suma(n) = suma( n % 10 + suma(n // 10) )  si n >= 10

El algoritmo se ejecuta una vez, se guarda cada paso y luego la interfaz
los va mostrando (paso a paso, automático o todo de golpe).
"""
import tkinter as tk
from tkinter import ttk, messagebox


# ---------------------------------------------------------------
# 1. Algoritmo: genera la lista de pasos de la prueba de escritorio
# ---------------------------------------------------------------
def generar_pasos(n_inicial):
    pasos = []
    pila = []

    def registrar(llamada, menor, div, mod, accion, resultado, tipo):
        pasos.append({
            "valores": (len(pasos) + 1, llamada, menor, div, mod, accion, resultado),
            "pila": list(pila),   # copia de la pila en este instante
            "tipo": tipo,         # base | esperar | continua
        })

    def suma(n):
        nombre = f"suma({n})"
        pila.append(nombre)

        # Caso base
        if n < 10:
            registrar(nombre, "Sí", "-", "-", "Caso base", str(n), "base")
            pila.pop()
            return n

        # Caso recursivo: primero la llamada interna
        registrar(nombre, "No", str(n // 10), str(n % 10),
                  f"Necesita suma({n // 10}) para armar su argumento",
                  "Esperar", "esperar")

        interno = suma(n // 10)
        arg = n % 10 + interno

        registrar(nombre + " continúa", "-", "-", "-",
                  f"suma({n // 10})={interno} → calcula suma({n % 10}+{interno}) = suma({arg})",
                  "Esperar", "continua")

        # Llamada externa (la recursión anidada)
        resultado = suma(arg)
        pila.pop()
        return resultado

    final = suma(n_inicial)
    return pasos, final


# ---------------------------------------------------------------
# 2. Interfaz gráfica
# ---------------------------------------------------------------
class App(tk.Tk):
    COLORES = {
        "base": "#d4edda",       # verde
        "esperar": "#fff3cd",    # amarillo
        "continua": "#d6e9f8",   # azul
    }

    def __init__(self):
        super().__init__()
        self.title("Recursión anidada - Prueba de escritorio")
        self.geometry("1050x600")
        self.minsize(900, 500)

        self.pasos = []
        self.final = None
        self.indice = 0          # cuántos pasos ya se mostraron
        self.n_actual = None
        self.job = None          # id del after() del modo automático

        self._estilos()
        self._construir()
        self.bind("<Return>", lambda e: self.iniciar())

    # ---------- construcción ----------
    def _estilos(self):
        st = ttk.Style(self)
        try:
            st.theme_use("clam")
        except tk.TclError:
            pass
        st.configure("Treeview", rowheight=26, font=("Segoe UI", 10))
        st.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        st.configure("Titulo.TLabel", font=("Segoe UI", 15, "bold"))
        st.configure("Formula.TLabel", font=("Consolas", 10))
        st.configure("Final.TLabel", font=("Segoe UI", 13, "bold"), foreground="#1b6e2d")

    def _construir(self):
        raiz = ttk.Frame(self, padding=12)
        raiz.pack(fill="both", expand=True)

        ttk.Label(raiz, text="Recursión anidada: prueba de escritorio",
                  style="Titulo.TLabel").pack(anchor="w")
        ttk.Label(raiz,
                  text="suma(n) = n  si n < 10   |   suma(n) = suma( n % 10 + suma(n / 10) )  si n ≥ 10",
                  style="Formula.TLabel").pack(anchor="w", pady=(2, 10))

        # --- barra de controles ---
        barra = ttk.Frame(raiz)
        barra.pack(fill="x")

        ttk.Label(barra, text="n =").pack(side="left")
        self.entrada = ttk.Entry(barra, width=12, font=("Segoe UI", 11))
        self.entrada.insert(0, "472")
        self.entrada.pack(side="left", padx=(4, 10))
        self.entrada.focus()

        ttk.Button(barra, text="Iniciar", command=self.iniciar).pack(side="left", padx=2)
        self.btn_sig = ttk.Button(barra, text="Siguiente paso ▶", command=self.siguiente,
                                  state="disabled")
        self.btn_sig.pack(side="left", padx=2)
        self.btn_auto = ttk.Button(barra, text="Reproducir ⏵", command=self.alternar_auto,
                                   state="disabled")
        self.btn_auto.pack(side="left", padx=2)
        self.btn_todo = ttk.Button(barra, text="Mostrar todo ⏭", command=self.mostrar_todo,
                                   state="disabled")
        self.btn_todo.pack(side="left", padx=2)
        ttk.Button(barra, text="Limpiar", command=self.limpiar).pack(side="left", padx=2)

        ttk.Label(barra, text="Velocidad:").pack(side="left", padx=(16, 4))
        self.velocidad = tk.Scale(barra, from_=1, to=10, orient="horizontal",
                                  length=120, showvalue=False)
        self.velocidad.set(5)
        self.velocidad.pack(side="left")

        # --- zona central: tabla + pila ---
        centro = ttk.Frame(raiz)
        centro.pack(fill="both", expand=True, pady=10)
        centro.columnconfigure(0, weight=1)
        centro.rowconfigure(0, weight=1)

        # tabla
        marco_tabla = ttk.LabelFrame(centro, text=" Prueba de escritorio ", padding=6)
        marco_tabla.grid(row=0, column=0, sticky="nsew")
        marco_tabla.rowconfigure(0, weight=1)
        marco_tabla.columnconfigure(0, weight=1)

        cols = ("paso", "llamada", "menor", "div", "mod", "accion", "resultado")
        self.tabla = ttk.Treeview(marco_tabla, columns=cols, show="headings")
        encabezados = {
            "paso": ("Paso", 50), "llamada": ("Llamada", 150), "menor": ("n < 10", 60),
            "div": ("n / 10", 60), "mod": ("n % 10", 60),
            "accion": ("Qué hace", 380), "resultado": ("Resultado", 80),
        }
        for c in cols:
            texto, ancho = encabezados[c]
            self.tabla.heading(c, text=texto)
            self.tabla.column(c, width=ancho, anchor="w" if c in ("llamada", "accion") else "center",
                              stretch=(c == "accion"))
        for tipo, color in self.COLORES.items():
            self.tabla.tag_configure(tipo, background=color)
        self.tabla.tag_configure("actual", background="#ffd27f")

        sb = ttk.Scrollbar(marco_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=sb.set)
        self.tabla.grid(row=0, column=0, sticky="nsew")
        sb.grid(row=0, column=1, sticky="ns")

        # pila de llamadas
        marco_pila = ttk.LabelFrame(centro, text=" Pila de llamadas ", padding=6)
        marco_pila.grid(row=0, column=1, sticky="ns", padx=(10, 0))
        self.lista_pila = tk.Listbox(marco_pila, width=20, font=("Consolas", 11),
                                     activestyle="none", height=12,
                                     selectbackground="#ffd27f", selectforeground="black")
        self.lista_pila.pack(fill="both", expand=True)
        ttk.Label(marco_pila, text="(arriba = llamada activa)",
                  font=("Segoe UI", 8)).pack(pady=(4, 0))

        # leyenda
        leyenda = ttk.Frame(raiz)
        leyenda.pack(fill="x")
        for texto, tipo in (("Caso base", "base"), ("Esperar (llamada interna)", "esperar"),
                            ("Continúa (llamada externa)", "continua")):
            tk.Label(leyenda, text=f"  {texto}  ", bg=self.COLORES[tipo],
                     font=("Segoe UI", 9)).pack(side="left", padx=(0, 6))

        # estado y resultado final
        self.lbl_estado = ttk.Label(raiz, text="Ingresa un número y presiona Iniciar.",
                                    font=("Segoe UI", 10))
        self.lbl_estado.pack(anchor="w", pady=(8, 0))
        self.lbl_final = ttk.Label(raiz, text="", style="Final.TLabel")
        self.lbl_final.pack(anchor="w")

    # ---------- lógica de control ----------
    def iniciar(self):
        self._detener_auto()
        texto = self.entrada.get().strip()
        if not texto.isdigit():
            messagebox.showwarning("Dato inválido", "Ingresa un número entero mayor o igual a 0.")
            return
        if len(texto) > 9:
            messagebox.showwarning("Número muy grande", "Usa un número de máximo 9 dígitos.")
            return

        self.n_actual = int(texto)
        self.pasos, self.final = generar_pasos(self.n_actual)
        self.indice = 0
        self._vaciar_tabla()
        self.lbl_final.config(text="")
        self.lbl_estado.config(
            text=f"{len(self.pasos)} pasos generados para n = {self.n_actual}. "
                 f"Usa «Siguiente paso» o «Reproducir».")
        for b in (self.btn_sig, self.btn_auto, self.btn_todo):
            b.config(state="normal")

    def limpiar(self):
        self._detener_auto()
        self.pasos, self.final, self.indice = [], None, 0
        self._vaciar_tabla()
        self.lbl_final.config(text="")
        self.lbl_estado.config(text="Ingresa un número y presiona Iniciar.")
        for b in (self.btn_sig, self.btn_auto, self.btn_todo):
            b.config(state="disabled")

    def siguiente(self):
        if self.indice >= len(self.pasos):
            self._terminar()
            return
        self._mostrar_paso(self.indice)
        self.indice += 1
        if self.indice >= len(self.pasos):
            self._terminar()

    def mostrar_todo(self):
        self._detener_auto()
        while self.indice < len(self.pasos):
            self._mostrar_paso(self.indice)
            self.indice += 1
        self._terminar()

    def alternar_auto(self):
        if self.job is not None:
            self._detener_auto()
        else:
            self.btn_auto.config(text="Pausar ⏸")
            self._tick()

    def _tick(self):
        if self.indice >= len(self.pasos):
            self._detener_auto()
            return
        self.siguiente()
        if self.indice < len(self.pasos):
            retraso = int(1300 - self.velocidad.get() * 120)   # 1180 ms ... 100 ms
            self.job = self.after(retraso, self._tick)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.job is not None:
            self.after_cancel(self.job)
            self.job = None
        self.btn_auto.config(text="Reproducir ⏵")

    # ---------- dibujo ----------
    def _vaciar_tabla(self):
        self.tabla.delete(*self.tabla.get_children())
        self.lista_pila.delete(0, "end")

    def _mostrar_paso(self, i):
        paso = self.pasos[i]

        # quitar resaltado de la fila anterior
        hijos = self.tabla.get_children()
        if hijos:
            prev = hijos[-1]
            tipo_prev = self.pasos[i - 1]["tipo"]
            self.tabla.item(prev, tags=(tipo_prev,))

        # agregar la nueva fila resaltada
        iid = self.tabla.insert("", "end", values=paso["valores"], tags=("actual",))
        self.tabla.see(iid)

        # actualizar la pila (la llamada activa arriba)
        self.lista_pila.delete(0, "end")
        for nombre in reversed(paso["pila"]):
            self.lista_pila.insert("end", nombre)
        if paso["pila"]:
            self.lista_pila.selection_set(0)

        v = paso["valores"]
        self.lbl_estado.config(text=f"Paso {v[0]} de {len(self.pasos)}:  {v[1]}  →  {v[5]}")

    def _terminar(self):
        hijos = self.tabla.get_children()
        if hijos and self.pasos:
            self.tabla.item(hijos[-1], tags=(self.pasos[-1]["tipo"],))
        for b in (self.btn_sig,):
            b.config(state="disabled")
        self._detener_auto()
        self.btn_auto.config(state="disabled")
        self.btn_todo.config(state="disabled")
        self.lista_pila.delete(0, "end")
        self.lbl_estado.config(text="Simulación terminada. La pila quedó vacía.")
        self.lbl_final.config(text=f"Resultado final: suma({self.n_actual}) = {self.final}")


if __name__ == "__main__":
    App().mainloop()
