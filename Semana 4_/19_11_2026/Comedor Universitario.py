
import tkinter as tk
from tkinter import ttk, messagebox
import unicodedata

# =====================================================
# DATOS DEL COMEDOR UNIVERSITARIO - UNAP
# =====================================================

PLATOS_ORIGINALES = [
    {"nombre": "Aji de gallina", "precio": 8, "unidades": 45, "emoji": "🍗"},
    {"nombre": "Chairo", "precio": 5, "unidades": 60, "emoji": "🍲"},
    {"nombre": "Trucha frita", "precio": 12, "unidades": 25, "emoji": "🐟"},
    {"nombre": "Lomo saltado", "precio": 10, "unidades": 50, "emoji": "🥘"},
    {"nombre": "Sopa de quinua", "precio": 4, "unidades": 70, "emoji": "🍜"},
    {"nombre": "Pollo broaster", "precio": 9, "unidades": 40, "emoji": "🍗"},
    {"nombre": "Cuy chactado", "precio": 25, "unidades": 8, "emoji": "🍖"},
    {"nombre": "Tallarin saltado", "precio": 7, "unidades": 30, "emoji": "🍝"}
]

COLORES = [
    "#F59E0B", "#3B82F6", "#10B981", "#8B5CF6",
    "#EF4444", "#06B6D4", "#EAB308", "#64748B"
]


def copiar_datos(datos):
    return [plato.copy() for plato in datos]


def normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


# =====================================================
# ORDENAMIENTO BURBUJA CON BANDERA
# =====================================================

def burbuja(datos):
    arreglo = copiar_datos(datos)

    comparaciones = 0
    intercambios = 0
    pasadas = 0

    pasos = []

    i = 0
    bandera = True

    while i < len(arreglo) - 1 and bandera:
        bandera = False
        pasadas += 1

        for j in range(len(arreglo) - 1 - i):
            comparaciones += 1

            a = arreglo[j]
            b = arreglo[j + 1]

            if (a["ingreso"] < b["ingreso"] or
                (a["ingreso"] == b["ingreso"] and
                 a["unidades"] < b["unidades"])):

                arreglo[j], arreglo[j + 1] = arreglo[j + 1], arreglo[j]

                intercambios += 1
                bandera = True

                descripcion = (
                    f"Intercambio: {a['nombre']} y {b['nombre']}"
                )
            else:
                descripcion = (
                    f"Comparando: {a['nombre']} y {b['nombre']}"
                )

            pasos.append({
                "datos": copiar_datos(arreglo),
                "comparaciones": comparaciones,
                "intercambios": intercambios,
                "pasadas": pasadas,
                "descripcion": descripcion
            })

        i += 1

    return arreglo, comparaciones, intercambios, pasadas, pasos


# =====================================================
# APLICACION PRINCIPAL
# =====================================================

class ComedorApp:

    def __init__(self, root):

        self.root = root
        self.root.title("El Menu del Comedor Universitario - UNAP")
        self.root.geometry("1450x900")
        self.root.minsize(1100, 720)
        self.root.configure(bg="#F1F5F9")

        self.datos = copiar_datos(PLATOS_ORIGINALES)

        for plato in self.datos:
            plato["ingreso"] = plato["precio"] * plato["unidades"]

        self.ranking = copiar_datos(self.datos)

        self.pasos = []
        self.paso_actual = 0
        self.animando = False
        self.velocidad = 450

        self.comparaciones = 0
        self.intercambios = 0
        self.pasadas = 0

        self.crear_estilos()
        self.crear_interfaz()
        self.actualizar_dashboard()
        self.actualizar_estadisticas()

    # =================================================
    # ESTILOS
    # =================================================

    def crear_estilos(self):

        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Treeview",
            background="white",
            foreground="#172554",
            rowheight=32,
            font=("Segoe UI", 10),
            fieldbackground="white"
        )

        estilo.configure(
            "Treeview.Heading",
            background="#1E3A8A",
            foreground="white",
            font=("Segoe UI", 10, "bold")
        )

        estilo.map(
            "Treeview",
            background=[("selected", "#BFDBFE")],
            foreground=[("selected", "#172554")]
        )

        estilo.configure(
            "TNotebook.Tab",
            padding=(18, 10),
            font=("Segoe UI", 10, "bold")
        )

    # =================================================
    # INTERFAZ
    # =================================================

    def crear_interfaz(self):

        encabezado = tk.Frame(self.root, bg="#172554", height=105)
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        tk.Label(
            encabezado,
            text="🍽️  EL MENU DEL COMEDOR UNIVERSITARIO",
            font=("Segoe UI", 23, "bold"),
            bg="#172554",
            fg="white"
        ).pack(pady=(15, 0))

        tk.Label(
            encabezado,
            text="UNAP | Analisis de ingresos y ordenamiento burbuja",
            font=("Segoe UI", 11),
            bg="#172554",
            fg="#BFDBFE"
        ).pack(pady=5)

        # BARRA DE HERRAMIENTAS
        barra = tk.Frame(self.root, bg="#E2E8F0")
        barra.pack(fill="x", padx=12, pady=8)

        self.boton(barra, "▶ Iniciar simulacion",
                   self.iniciar_simulacion, "#16A34A").pack(
                       side="left", padx=5, pady=5)

        self.boton(barra, "↻ Reiniciar",
                   self.reiniciar, "#64748B").pack(
                       side="left", padx=5)

        self.boton(barra, "📊 Ver resultados",
                   self.ir_resultados, "#2563EB").pack(
                       side="left", padx=5)

        self.boton(barra, "🔎 Buscar plato",
                   self.ir_busqueda, "#7C3AED").pack(
                       side="left", padx=5)

        self.boton(barra, "📈 Comparar casos",
                   self.ir_comparacion, "#EA580C").pack(
                       side="left", padx=5)

        tk.Label(
            barra,
            text="Velocidad:",
            bg="#E2E8F0",
            font=("Segoe UI", 10, "bold")
        ).pack(side="left", padx=(15, 4))

        self.velocidad_var = tk.StringVar(value="Normal")

        velocidad = ttk.Combobox(
            barra,
            textvariable=self.velocidad_var,
            values=["Rapida", "Normal", "Lenta"],
            state="readonly",
            width=10
        )
        velocidad.pack(side="left")
        velocidad.bind("<<ComboboxSelected>>", self.cambiar_velocidad)

        # PESTAÑAS
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=5)

        self.tab_dashboard = tk.Frame(self.notebook, bg="#F1F5F9")
        self.tab_busqueda = tk.Frame(self.notebook, bg="#F1F5F9")
        self.tab_comparacion = tk.Frame(self.notebook, bg="#F1F5F9")
        self.tab_interpretacion = tk.Frame(self.notebook, bg="#F1F5F9")

        self.notebook.add(self.tab_dashboard, text="  Dashboard  ")
        self.notebook.add(self.tab_busqueda, text="  Busqueda  ")
        self.notebook.add(self.tab_comparacion, text="  Comparacion  ")
        self.notebook.add(self.tab_interpretacion, text="  Interpretacion  ")

        self.crear_dashboard()
        self.crear_busqueda()
        self.crear_comparacion()
        self.crear_interpretacion()

        self.estado = tk.StringVar(
            value="Sistema listo. Presiona Iniciar simulacion."
        )

        tk.Label(
            self.root,
            textvariable=self.estado,
            bg="#172554",
            fg="white",
            anchor="w",
            font=("Segoe UI", 10),
            padx=12,
            pady=7
        ).pack(fill="x")

    def boton(self, padre, texto, comando, color):

        return tk.Button(
            padre,
            text=texto,
            command=comando,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=12,
            pady=9,
            cursor="hand2"
        )

    # =================================================
    # DASHBOARD
    # =================================================

    def crear_dashboard(self):

        tarjetas = tk.Frame(self.tab_dashboard, bg="#F1F5F9")
        tarjetas.pack(fill="x", padx=8, pady=8)

        self.tarjetas_valores = {}

        indicadores = [
            ("Ingreso total", "total"),
            ("Promedio por plato", "promedio"),
            ("Precio promedio/unidad", "precio"),
            ("Unidades vendidas", "unidades")
        ]

        for titulo, clave in indicadores:

            tarjeta = tk.Frame(
                tarjetas,
                bg="white",
                highlightbackground="#CBD5E1",
                highlightthickness=1
            )

            tarjeta.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5
            )

            tk.Label(
                tarjeta,
                text=titulo,
                bg="white",
                fg="#64748B",
                font=("Segoe UI", 10, "bold")
            ).pack(pady=(10, 3))

            valor = tk.Label(
                tarjeta,
                text="S/ 0.00",
                bg="white",
                fg="#1D4ED8",
                font=("Segoe UI", 18, "bold")
            )
            valor.pack(pady=(0, 10))

            self.tarjetas_valores[clave] = valor

        # CONTENEDOR DE GRAFICO
        panel = tk.LabelFrame(
            self.tab_dashboard,
            text="📊 Ranking de ingresos - Mayor a menor",
            font=("Segoe UI", 12, "bold"),
            bg="white",
            fg="#172554",
            padx=8,
            pady=8
        )
        panel.pack(fill="both", expand=True, padx=12, pady=5)

        self.grafico = tk.Canvas(
            panel,
            bg="white",
            height=350,
            highlightthickness=0
        )
        self.grafico.pack(fill="both", expand=True)

        self.grafico.bind("<Configure>", self.redibujar_grafico)

        # INFORMACION DE ANIMACION
        info = tk.Frame(self.tab_dashboard, bg="#F1F5F9")
        info.pack(fill="x", padx=12, pady=5)

        self.texto_paso = tk.StringVar(
            value="Esperando inicio de simulacion..."
        )

        tk.Label(
            info,
            textvariable=self.texto_paso,
            bg="#F1F5F9",
            fg="#1E40AF",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        self.progreso = ttk.Progressbar(
            info,
            mode="determinate",
            maximum=100
        )
        self.progreso.pack(fill="x", pady=5)

        self.texto_contadores = tk.StringVar(
            value="Comparaciones: 0 | Intercambios: 0 | Pasadas: 0"
        )

        tk.Label(
            info,
            textvariable=self.texto_contadores,
            bg="#F1F5F9",
            fg="#334155",
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        # TABLA DE PLATOS
        tabla_panel = tk.LabelFrame(
            self.tab_dashboard,
            text="📋 Datos de los platos",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg="#172554"
        )
        tabla_panel.pack(fill="x", padx=12, pady=5)

        columnas = ("nombre", "precio", "unidades", "ingreso")

        self.tabla = ttk.Treeview(
            tabla_panel,
            columns=columnas,
            show="headings",
            height=5
        )

        self.tabla.heading("nombre", text="Plato")
        self.tabla.heading("precio", text="Precio (S/)")
        self.tabla.heading("unidades", text="Unidades")
        self.tabla.heading("ingreso", text="Ingreso (S/)")

        self.tabla.column("nombre", width=280)
        self.tabla.column("precio", width=120, anchor="center")
        self.tabla.column("unidades", width=120, anchor="center")
        self.tabla.column("ingreso", width=150, anchor="center")

        self.tabla.pack(fill="x", padx=5, pady=5)

        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar_plato)

    # =================================================
    # GRAFICO DE BARRAS DINAMICO
    # =================================================

    def dibujar_barras(self, datos):

        self.grafico.delete("all")

        ancho = self.grafico.winfo_width()
        alto = self.grafico.winfo_height()

        if ancho < 100 or alto < 100:
            return

        margen_izq = 65
        margen_der = 25
        margen_sup = 35
        margen_inf = 90

        ancho_util = ancho - margen_izq - margen_der
        alto_util = alto - margen_sup - margen_inf

        maximo = max(
            [p["ingreso"] for p in datos] + [1]
        )

        # LINEAS DEL GRAFICO
        for valor in range(0, 601, 100):

            y = margen_sup + alto_util * (1 - valor / 600)

            self.grafico.create_line(
                margen_izq, y,
                ancho - margen_der, y,
                fill="#E2E8F0"
            )

            self.grafico.create_text(
                margen_izq - 30, y,
                text=str(valor),
                fill="#475569",
                font=("Segoe UI", 9)
            )

        cantidad = len(datos)
        espacio = ancho_util / cantidad
        ancho_barra = espacio * 0.55

        for i, plato in enumerate(datos):

            x_centro = margen_izq + espacio * (i + 0.5)

            altura = (
                plato["ingreso"] / maximo
            ) * alto_util

            x1 = x_centro - ancho_barra / 2
            x2 = x_centro + ancho_barra / 2

            y1 = margen_sup + alto_util - altura
            y2 = margen_sup + alto_util

            color = COLORES[i % len(COLORES)]

            etiqueta = f"barra_{i}"

            self.grafico.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="white",
                width=2,
                tags=(etiqueta, "barra")
            )

            self.grafico.create_text(
                x_centro,
                y1 - 14,
                text=f"S/{plato['ingreso']}",
                fill="#172554",
                font=("Segoe UI", 9, "bold"),
                tags=(etiqueta,)
            )

            nombre = plato["nombre"].replace(" ", "\n", 1)

            self.grafico.create_text(
                x_centro,
                y2 + 27,
                text=nombre,
                fill="#334155",
                font=("Segoe UI", 8, "bold"),
                width=espacio - 3,
                tags=(etiqueta,)
            )

            self.grafico.tag_bind(
                etiqueta,
                "<Button-1>",
                lambda evento, p=plato: self.mostrar_detalle(p)
            )

            self.grafico.tag_bind(
                etiqueta,
                "<Enter>",
                lambda evento: self.grafico.config(cursor="hand2")
            )

            self.grafico.tag_bind(
                etiqueta,
                "<Leave>",
                lambda evento: self.grafico.config(cursor="")
            )

        self.grafico.create_text(
            ancho / 2,
            alto - 12,
            text="Haz clic en una barra para consultar el plato",
            fill="#64748B",
            font=("Segoe UI", 9, "italic")
        )

    def redibujar_grafico(self, evento=None):

        self.dibujar_barras(self.ranking)

    def mostrar_detalle(self, plato):

        texto = (
            f"{plato['emoji']} {plato['nombre']}\n\n"
            f"Precio: S/ {plato['precio']:.2f}\n"
            f"Unidades vendidas: {plato['unidades']}\n"
            f"Ingreso generado: S/ {plato['ingreso']:.2f}"
        )

        messagebox.showinfo("Detalle del plato", texto)

        self.estado.set(
            f"Plato seleccionado: {plato['nombre']} "
            f"| Ingreso: S/ {plato['ingreso']:.2f}"
        )

    # =================================================
    # TABLA Y ESTADISTICAS
    # =================================================

    def actualizar_dashboard(self):

        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        for plato in self.ranking:

            self.tabla.insert(
                "",
                "end",
                values=(
                    plato["nombre"],
                    f"{plato['precio']:.2f}",
                    plato["unidades"],
                    f"{plato['ingreso']:.2f}"
                )
            )

        self.dibujar_barras(self.ranking)

    def actualizar_estadisticas(self):

        total = sum(p["ingreso"] for p in self.datos)
        unidades = sum(p["unidades"] for p in self.datos)
        promedio = total / len(self.datos)
        precio_promedio = total / unidades

        self.tarjetas_valores["total"].config(
            text=f"S/ {total:,.2f}"
        )

        self.tarjetas_valores["promedio"].config(
            text=f"S/ {promedio:.2f}"
        )

        self.tarjetas_valores["precio"].config(
            text=f"S/ {precio_promedio:.2f}"
        )

        self.tarjetas_valores["unidades"].config(
            text=str(unidades)
        )

    def seleccionar_plato(self, evento):

        seleccionado = self.tabla.selection()

        if not seleccionado:
            return

        valores = self.tabla.item(seleccionado[0], "values")

        self.estado.set(
            f"Seleccionaste: {valores[0]} | "
            f"Ingreso: S/ {valores[3]}"
        )

    # =================================================
    # ANIMACION DEL ORDENAMIENTO
    # =================================================

    def cambiar_velocidad(self, evento=None):

        opciones = {
            "Rapida": 120,
            "Normal": 450,
            "Lenta": 900
        }

        self.velocidad = opciones[self.velocidad_var.get()]

    def iniciar_simulacion(self):

        if self.animando:
            messagebox.showinfo(
                "Simulacion",
                "La simulacion ya esta en ejecucion."
            )
            return

        self.pasos = []
        self.paso_actual = 0

        resultado = burbuja(self.datos)

        self.ranking_final = resultado[0]
        self.comparaciones = resultado[1]
        self.intercambios = resultado[2]
        self.pasadas = resultado[3]
        self.pasos = resultado[4]

        self.ranking = copiar_datos(self.datos)

        self.animando = True

        self.progreso["value"] = 0

        self.estado.set("Iniciando ordenamiento burbuja...")

        self.animar_paso()

    def animar_paso(self):

        if self.paso_actual >= len(self.pasos):

            self.ranking = copiar_datos(self.ranking_final)

            self.actualizar_dashboard()

            self.texto_paso.set(
                "Simulacion finalizada: ranking ordenado correctamente."
            )

            self.texto_contadores.set(
                f"Comparaciones: {self.comparaciones} | "
                f"Intercambios: {self.intercambios} | "
                f"Pasadas: {self.pasadas}"
            )

            self.progreso["value"] = 100

            self.animando = False

            self.estado.set(
                "Ordenamiento completado. Puedes consultar los resultados."
            )

            self.generar_interpretacion()

            messagebox.showinfo(
                "Simulacion terminada",
                f"Ordenamiento completado.\n\n"
                f"Comparaciones: {self.comparaciones}\n"
                f"Intercambios: {self.intercambios}\n"
                f"Pasadas: {self.pasadas}"
            )

            return

        paso = self.pasos[self.paso_actual]

        self.ranking = paso["datos"]

        self.dibujar_barras(self.ranking)

        self.texto_paso.set(
            f"Paso {self.paso_actual + 1} de {len(self.pasos)}: "
            f"{paso['descripcion']}"
        )

        self.texto_contadores.set(
            f"Comparaciones: {paso['comparaciones']} | "
            f"Intercambios: {paso['intercambios']} | "
            f"Pasadas: {paso['pasadas']}"
        )

        porcentaje = (
            (self.paso_actual + 1) / len(self.pasos)
        ) * 100

        self.progreso["value"] = porcentaje

        self.paso_actual += 1

        self.root.after(
            self.velocidad,
            self.animar_paso
        )

    def reiniciar(self):

        self.animando = False

        self.datos = copiar_datos(PLATOS_ORIGINALES)

        for plato in self.datos:
            plato["ingreso"] = plato["precio"] * plato["unidades"]

        self.ranking = copiar_datos(self.datos)

        self.pasos = []
        self.paso_actual = 0

        self.comparaciones = 0
        self.intercambios = 0
        self.pasadas = 0

        self.progreso["value"] = 0

        self.texto_paso.set(
            "Sistema reiniciado. Esperando simulacion."
        )

        self.texto_contadores.set(
            "Comparaciones: 0 | Intercambios: 0 | Pasadas: 0"
        )

        self.actualizar_dashboard()

        self.estado.set("Datos originales restaurados.")

    # =================================================
    # BUSQUEDA SECUENCIAL
    # =================================================

    def crear_busqueda(self):

        tk.Label(
            self.tab_busqueda,
            text="🔎 BUSQUEDA SECUENCIAL DE PLATOS",
            font=("Segoe UI", 18, "bold"),
            bg="#F1F5F9",
            fg="#172554"
        ).pack(pady=20)

        panel = tk.Frame(
            self.tab_busqueda,
            bg="white",
            padx=20,
            pady=20
        )
        panel.pack(fill="x", padx=35)

        tk.Label(
            panel,
            text="Ingrese el nombre del plato:",
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).pack(anchor="w")

        self.entrada_busqueda = tk.Entry(
            panel,
            font=("Segoe UI", 13),
            width=35
        )
        self.entrada_busqueda.pack(anchor="w", pady=10)

        self.boton(
            panel,
            "Buscar plato",
            self.buscar_plato,
            "#2563EB"
        ).pack(anchor="w")

        self.resultado_busqueda = tk.Text(
            self.tab_busqueda,
            height=12,
            font=("Consolas", 11),
            bg="white",
            fg="#172554",
            wrap="word"
        )
        self.resultado_busqueda.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=15
        )

        self.boton(
            self.tab_busqueda,
            "Buscar primer ingreso menor a S/ 250",
            self.buscar_menor,
            "#7C3AED"
        ).pack(pady=8)

    def buscar_plato(self):

        nombre = normalizar(self.entrada_busqueda.get().strip())

        if not nombre:
            messagebox.showwarning(
                "Atencion",
                "Escriba el nombre de un plato."
            )
            return

        comparaciones = 0
        encontrado = None
        posicion = -1

        for i, plato in enumerate(self.datos):

            comparaciones += 1

            if normalizar(plato["nombre"]) == nombre:
                encontrado = plato
                posicion = i
                break

        self.resultado_busqueda.delete("1.0", "end")

        if encontrado:

            texto = (
                "RESULTADO DE BUSQUEDA\n"
                "============================\n\n"
                f"Plato: {encontrado['nombre']}\n"
                f"Precio: S/ {encontrado['precio']:.2f}\n"
                f"Unidades: {encontrado['unidades']}\n"
                f"Ingreso: S/ {encontrado['ingreso']:.2f}\n\n"
                f"Indice del arreglo: {posicion}\n"
                f"Posicion: {posicion + 1}\n"
                f"Comparaciones: {comparaciones}\n"
                "Estado: PLATO ENCONTRADO"
            )

        else:

            texto = (
                "RESULTADO DE BUSQUEDA\n"
                "============================\n\n"
                "El plato no existe en los registros.\n\n"
                f"Comparaciones realizadas: {comparaciones}\n"
                "Estado: NO ENCONTRADO"
            )

        self.resultado_busqueda.insert("end", texto)

    def buscar_menor(self):

        comparaciones = 0
        encontrado = None

        for plato in self.ranking:

            comparaciones += 1

            if plato["ingreso"] < 250:
                encontrado = plato
                break

        self.resultado_busqueda.delete("1.0", "end")

        if encontrado:

            texto = (
                "BUSQUEDA DEL PRIMER INGRESO MENOR A S/ 250\n"
                "============================================\n\n"
                f"Plato: {encontrado['nombre']}\n"
                f"Ingreso: S/ {encontrado['ingreso']:.2f}\n"
                f"Unidades: {encontrado['unidades']}\n"
                f"Posicion en ranking: "
                f"{self.ranking.index(encontrado) + 1}\n"
                f"Comparaciones: {comparaciones}\n\n"
                "Resultado: PRIMER PLATO QUE CUMPLE LA CONDICION."
            )

        else:
            texto = "No hay platos con ingreso menor a S/ 250."

        self.resultado_busqueda.insert("end", texto)

    # =================================================
    # COMPARACION DE ESCENARIOS
    # =================================================

    def crear_comparacion(self):

        tk.Label(
            self.tab_comparacion,
            text="📈 COMPARACION DE ESCENARIOS",
            font=("Segoe UI", 18, "bold"),
            bg="#F1F5F9",
            fg="#172554"
        ).pack(pady=15)

        tk.Label(
            self.tab_comparacion,
            text="Compara el mejor caso, caso original y peor caso.",
            bg="#F1F5F9",
            font=("Segoe UI", 11)
        ).pack(pady=5)

        self.boton(
            self.tab_comparacion,
            "Calcular comparacion",
            self.calcular_escenarios,
            "#EA580C"
        ).pack(pady=12)

        columnas = (
            "escenario",
            "comparaciones",
            "intercambios",
            "pasadas"
        )

        self.tabla_escenarios = ttk.Treeview(
            self.tab_comparacion,
            columns=columnas,
            show="headings",
            height=5
        )

        titulos = [
            ("escenario", "Escenario"),
            ("comparaciones", "Comparaciones"),
            ("intercambios", "Intercambios"),
            ("pasadas", "Pasadas")
        ]

        for columna, titulo in titulos:
            self.tabla_escenarios.heading(columna, text=titulo)
            self.tabla_escenarios.column(
                columna, width=180, anchor="center"
            )

        self.tabla_escenarios.pack(
            fill="x",
            padx=30,
            pady=15
        )

        self.grafico_comparacion = tk.Canvas(
            self.tab_comparacion,
            height=300,
            bg="white",
            highlightthickness=1,
            highlightbackground="#CBD5E1"
        )
        self.grafico_comparacion.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

    def calcular_escenarios(self):

        # CASO ORIGINAL
        original = copiar_datos(self.datos)

        # MEJOR CASO
        ordenado = burbuja(self.datos)[0]

        # PEOR CASO: INVERTIR EL RANKING CORRECTO
        invertido = list(reversed(ordenado))

        escenarios = [
            ("Caso original", original),
            ("Mejor caso", ordenado),
            ("Peor caso", invertido)
        ]

        self.resultados_escenarios = []

        for nombre, datos in escenarios:

            resultado = burbuja(datos)

            registro = {
                "nombre": nombre,
                "comparaciones": resultado[1],
                "intercambios": resultado[2],
                "pasadas": resultado[3]
            }

            self.resultados_escenarios.append(registro)

        for fila in self.tabla_escenarios.get_children():
            self.tabla_escenarios.delete(fila)

        for resultado in self.resultados_escenarios:

            self.tabla_escenarios.insert(
                "",
                "end",
                values=(
                    resultado["nombre"],
                    resultado["comparaciones"],
                    resultado["intercambios"],
                    resultado["pasadas"]
                )
            )

        self.dibujar_comparacion()

        self.estado.set("Comparacion de escenarios calculada.")

    def dibujar_comparacion(self):

        canvas = self.grafico_comparacion
        canvas.delete("all")

        if not hasattr(self, "resultados_escenarios"):
            return

        ancho = canvas.winfo_width()
        alto = canvas.winfo_height()

        if ancho < 100:
            return

        maximo = 30

        colores = ["#2563EB", "#16A34A", "#DC2626"]

        etiquetas = ["Comparaciones", "Intercambios", "Pasadas"]

        datos = [
            [
                r["comparaciones"],
                r["intercambios"],
                r["pasadas"]
            ]
            for r in self.resultados_escenarios
        ]

        canvas.create_text(
            ancho / 2,
            20,
            text="OPERACIONES REALIZADAS POR ESCENARIO",
            font=("Segoe UI", 12, "bold"),
            fill="#172554"
        )

        margen = 55
        espacio = (ancho - 2 * margen) / 3

        for grupo in range(3):

            centro = margen + espacio * (grupo + 0.5)

            for i in range(3):

                valor = datos[i][grupo]

                altura = valor / maximo * (alto - 110)

                x = centro + (i - 1) * 42

                canvas.create_rectangle(
                    x - 14,
                    alto - 50 - altura,
                    x + 14,
                    alto - 50,
                    fill=colores[i],
                    outline=""
                )

                canvas.create_text(
                    x,
                    alto - 62 - altura,
                    text=str(valor),
                    font=("Segoe UI", 9, "bold"),
                    fill="#172554"
                )

            canvas.create_text(
                centro,
                alto - 25,
                text=etiquetas[grupo],
                font=("Segoe UI", 9, "bold"),
                fill="#334155"
            )

        leyenda = [
            ("Original", "#2563EB"),
            ("Mejor", "#16A34A"),
            ("Peor", "#DC2626")
        ]

        for i, (nombre, color) in enumerate(leyenda):

            x = margen + i * 130

            canvas.create_rectangle(
                x,
                40,
                x + 14,
                54,
                fill=color,
                outline=""
            )

            canvas.create_text(
                x + 50,
                47,
                text=nombre,
                font=("Segoe UI", 9),
                fill="#334155"
            )

    # =================================================
    # INTERPRETACION ESTADISTICA
    # =================================================

    def crear_interpretacion(self):

        tk.Label(
            self.tab_interpretacion,
            text="📚 INTERPRETACION ESTADISTICA DE RESULTADOS",
            font=("Segoe UI", 17, "bold"),
            bg="#F1F5F9",
            fg="#172554"
        ).pack(pady=15)

        self.texto_interpretacion = tk.Text(
            self.tab_interpretacion,
            font=("Segoe UI", 11),
            bg="white",
            fg="#172554",
            wrap="word",
            padx=20,
            pady=15,
            spacing1=4,
            spacing3=7
        )

        self.texto_interpretacion.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.generar_interpretacion()

    def generar_interpretacion(self):

        total = sum(p["ingreso"] for p in self.datos)
        unidades = sum(p["unidades"] for p in self.datos)

        promedio = total / len(self.datos)
        precio_promedio = total / unidades

        superiores = [
            p for p in self.datos
            if p["ingreso"] > promedio
        ]

        mas_rentable = max(
            self.datos,
            key=lambda p: p["ingreso"]
        )

        mas_vendido = max(
            self.datos,
            key=lambda p: p["unidades"]
        )

        proporcion = mas_rentable["ingreso"] / total * 100

        texto = f"""
====================================================
        INTERPRETACION ESTADISTICA
====================================================

1. ANALISIS ECONOMICO GENERAL

El comedor universitario registro un ingreso total
de S/ {total:.2f}, producto de la venta de {unidades}
unidades correspondientes a los ocho platos.

El ingreso promedio por tipo de plato fue de
S/ {promedio:.2f}. Esto significa que, si el ingreso
total se distribuyera equitativamente entre los
ocho platos, cada uno representaria esa cantidad.

El precio promedio ponderado por unidad vendida
fue de S/ {precio_promedio:.2f}. Este indicador se
obtiene dividiendo el ingreso total entre todas
las unidades vendidas.

2. ANALISIS DE RENTABILIDAD

El plato que genero el mayor ingreso fue
{mas_rentable['nombre']}, con S/ {mas_rentable['ingreso']:.2f}.

Este plato representa el {proporcion:.2f}% del ingreso
total del comedor.

Por otro lado, el plato mas vendido fue
{mas_vendido['nombre']}, con {mas_vendido['unidades']}
unidades.

Esto demuestra que el plato con mayor cantidad
de ventas no necesariamente es el que genera
el mayor ingreso economico.

3. ANALISIS DEL PROMEDIO

Se identificaron {len(superiores)} platos con ingresos
superiores al promedio de S/ {promedio:.2f}.

Estos platos son:
{chr(10).join('- ' + p['nombre'] + ': S/ ' + format(p['ingreso'], '.2f') for p in superiores)}

Estos resultados permiten identificar los platos
que tienen una contribucion economica superior
al promedio del conjunto.

4. ANALISIS DEL ORDENAMIENTO

El metodo burbuja con bandera organiza los platos
de mayor a menor ingreso.

Cuando dos platos presentan el mismo ingreso,
se utiliza un segundo criterio: la cantidad de
unidades vendidas.

Este criterio permite establecer un ranking
ordenado y resolver los empates de manera objetiva.

5. ANALISIS DE EFICIENCIA

El numero de comparaciones representa las veces
que el algoritmo evalua dos elementos.

Los intercambios representan los cambios de
posicion necesarios para organizar los platos.

Las pasadas representan las ejecuciones completas
del recorrido de comparaciones.

En el mejor caso, los datos ya estan ordenados.
La bandera permite detener el algoritmo despues
de comprobar que no existen intercambios.

En el peor caso, los datos estan invertidos y
se necesita una mayor cantidad de operaciones
para completar el ordenamiento.

6. INTERPRETACION DE LA BUSQUEDA

La busqueda secuencial revisa los elementos
uno por uno hasta encontrar el plato solicitado.

Si el elemento se encuentra al inicio, necesita
pocas comparaciones. Si esta al final o no existe,
debe revisar una mayor cantidad de elementos.

7. CONCLUSION ESTADISTICA

El analisis permite diferenciar tres aspectos:
cantidad vendida, precio unitario e ingreso total.

Para tomar decisiones administrativas no basta
con identificar el plato mas vendido. Tambien
se debe analizar cuanto dinero genera cada uno.

El ranking facilita reconocer los platos que
aportan mayores ingresos y proporciona informacion
para evaluar las decisiones del comedor.

IMPORTANTE:
Los ingresos calculados representan ventas brutas.
No equivalen a ganancias netas, porque no se han
descontado los costos de preparacion, insumos,
personal y otros gastos operativos.
"""

        self.texto_interpretacion.config(state="normal")
        self.texto_interpretacion.delete("1.0", "end")
        self.texto_interpretacion.insert("end", texto)
        self.texto_interpretacion.config(state="disabled")

    # =================================================
    # NAVEGACION
    # =================================================

    def ir_resultados(self):
        self.notebook.select(self.tab_dashboard)

    def ir_busqueda(self):
        self.notebook.select(self.tab_busqueda)

    def ir_comparacion(self):
        self.notebook.select(self.tab_comparacion)


# =====================================================
# EJECUCION DEL PROGRAMA
# =====================================================

if __name__ == "__main__":

    ventana = tk.Tk()

    aplicacion = ComedorApp(ventana)

    ventana.mainloop()
