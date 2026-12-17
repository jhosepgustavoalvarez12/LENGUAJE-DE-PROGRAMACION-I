import tkinter as tk
from tkinter import ttk, messagebox

# ============================================================
#       BUSQUEDA SECUENCIAL POR APELLIDO PATERNO
# ============================================================

ventana = tk.Tk()
ventana.title("BUSQUEDA SECUENCIAL")
ventana.geometry("1100x760")
ventana.configure(bg="#101827")
ventana.resizable(False, False)

# PALETA DE COLORES
FONDO = "#101827"
PANEL = "#1B2940"
PANEL_CLARO = "#243650"
AZUL = "#38BDF8"
CELESTE = "#67E8F9"
VERDE = "#34D399"
ROJO = "#FB7185"
AMARILLO = "#FBBF24"
BLANCO = "#F8FAFC"
GRIS = "#A8B6C8"
MORADO = "#A78BFA"

registros = []
coincidencias = []
apellido_buscar = ""
indice = 0
iteracion = 0
animacion_activa = False

# ============================================================
# ESTILOS Y FUNCIONES GENERALES
# ============================================================

def limpiar_ventana():
    for widget in ventana.winfo_children():
        widget.destroy()


def configurar_estilos():
    estilo = ttk.Style()
    estilo.theme_use("clam")

    estilo.configure(
        "Treeview",
        background=PANEL_CLARO,
        foreground=BLANCO,
        fieldbackground=PANEL_CLARO,
        rowheight=29,
        borderwidth=0,
        font=("Segoe UI", 9)
    )
    estilo.configure(
        "Treeview.Heading",
        background="#334967",
        foreground=BLANCO,
        relief="flat",
        font=("Segoe UI", 9, "bold")
    )
    estilo.map(
        "Treeview",
        background=[("selected", "#2563EB")],
        foreground=[("selected", BLANCO)]
    )
    estilo.map(
        "Treeview.Heading",
        background=[("active", "#456184")]
    )


def crear_titulo(subtitulo):
    tk.Label(
        ventana,
        text="BUSQUEDA SECUENCIAL",
        font=("Segoe UI", 24, "bold"),
        bg=FONDO,
        fg=BLANCO
    ).pack(pady=(14, 2))

    tk.Label(
        ventana,
        text=subtitulo,
        font=("Segoe UI", 11, "bold"),
        bg=FONDO,
        fg=AZUL
    ).pack(pady=(0, 12))


def crear_boton(parent, texto, color, comando, ancho=22):
    return tk.Button(
        parent,
        text=texto,
        font=("Segoe UI", 10, "bold"),
        bg=color,
        fg="#08111F",
        activebackground=color,
        activeforeground="#08111F",
        width=ancho,
        height=2,
        bd=0,
        relief="flat",
        cursor="hand2",
        command=comando
    )


# ============================================================
# MENU PRINCIPAL
# ============================================================

def menu_inicio():
    limpiar_ventana()

    marco = tk.Frame(ventana, bg=FONDO)
    marco.pack(expand=True)

    tk.Label(
        marco,
        text="⌕",
        font=("Segoe UI Symbol", 76, "bold"),
        bg=FONDO,
        fg=AMARILLO
    ).pack(pady=(0, 4))

    tk.Label(
        marco,
        text="BUSQUEDA SECUENCIAL",
        font=("Segoe UI", 31, "bold"),
        bg=FONDO,
        fg=BLANCO
    ).pack(pady=5)

    tk.Label(
        marco,
        text="BUSQUEDA POR APELLIDO PATERNO",
        font=("Segoe UI", 15, "bold"),
        bg=FONDO,
        fg=AZUL
    ).pack(pady=5)

    tk.Label(
        marco,
        text="SISTEMA DE REGISTRO Y CONSULTA DE PERSONAS",
        font=("Segoe UI", 11),
        bg=FONDO,
        fg=GRIS
    ).pack(pady=12)

    tarjeta = tk.Frame(marco, bg=PANEL, padx=35, pady=18)
    tarjeta.pack(pady=14)

    tk.Label(
        tarjeta,
        text="5 REGISTROS PERSONALES",
        font=("Segoe UI", 13, "bold"),
        bg=PANEL,
        fg=VERDE
    ).pack()

    tk.Label(
        tarjeta,
        text="DNI  |  APELLIDO PATERNO  |  APELLIDO MATERNO  |  NOMBRES",
        font=("Segoe UI", 9),
        bg=PANEL,
        fg=GRIS
    ).pack(pady=(7, 0))

    crear_boton(
        marco, "▶  INICIAR SISTEMA", AZUL, menu_registro, 27
    ).pack(pady=12)

    crear_boton(
        marco, "SALIR", "#475569", ventana.destroy, 17
    ).pack(pady=5)


# ============================================================
# REGISTRO DE CINCO PERSONAS
# ============================================================

def menu_registro():
    limpiar_ventana()
    crear_titulo("REGISTRO DE CINCO PERSONAS")

    panel = tk.Frame(ventana, bg=PANEL, padx=22, pady=12)
    panel.pack(padx=25, pady=4)

    tk.Label(
        panel,
        text="INGRESAR DATOS PERSONALES",
        font=("Segoe UI", 12, "bold"),
        bg=PANEL,
        fg=CELESTE
    ).grid(row=0, column=0, columnspan=2, pady=(0, 8))

    definiciones = [
        ("DNI (8 digitos)", "dni"),
        ("Apellido paterno", "paterno"),
        ("Apellido materno", "materno"),
        ("Nombres", "nombres")
    ]

    entradas = {}

    for fila, (rotulo, clave) in enumerate(definiciones, start=1):
        tk.Label(
            panel,
            text=rotulo + ":",
            font=("Segoe UI", 10, "bold"),
            bg=PANEL,
            fg=BLANCO
        ).grid(row=fila, column=0, sticky="w", padx=10, pady=5)

        entrada = tk.Entry(
            panel,
            font=("Segoe UI", 11),
            width=31,
            bg="#F1F5F9",
            fg="#111827",
            insertbackground="#111827",
            relief="flat"
        )
        entrada.grid(row=fila, column=1, padx=10, pady=5, ipady=5)
        entradas[clave] = entrada

    estado = tk.Label(
        ventana,
        text=f"REGISTROS INGRESADOS: {len(registros)} / 5",
        font=("Segoe UI", 11, "bold"),
        bg=FONDO,
        fg=VERDE
    )
    estado.pack(pady=8)

    marco_tabla = tk.Frame(ventana, bg=FONDO)
    marco_tabla.pack(padx=20, pady=4)

    columnas = ("dni", "paterno", "materno", "nombres")
    tabla = ttk.Treeview(
        marco_tabla,
        columns=columnas,
        show="headings",
        height=5
    )

    encabezados = [
        ("dni", "DNI", 120),
        ("paterno", "APELLIDO PATERNO", 190),
        ("materno", "APELLIDO MATERNO", 190),
        ("nombres", "NOMBRES", 300)
    ]

    for col, titulo, ancho in encabezados:
        tabla.heading(col, text=titulo)
        tabla.column(col, width=ancho, anchor="center")

    tabla.pack()

    for persona in registros:
        tabla.insert(
            "", "end",
            values=(
                persona["dni"],
                persona["paterno"],
                persona["materno"],
                persona["nombres"]
            )
        )

    def registrar():
        if len(registros) >= 5:
            messagebox.showinfo("REGISTROS COMPLETOS", "Ya se ingresaron los cinco registros.")
            return

        dni = entradas["dni"].get().strip()
        paterno = entradas["paterno"].get().strip()
        materno = entradas["materno"].get().strip()
        nombres = entradas["nombres"].get().strip()

        if not dni.isdigit() or len(dni) != 8:
            messagebox.showerror("DNI INCORRECTO", "El DNI debe contener exactamente 8 digitos.")
            entradas["dni"].focus()
            return

        if not paterno or not materno or not nombres:
            messagebox.showerror("DATOS INCOMPLETOS", "Complete todos los campos.")
            return

        if any(p["dni"] == dni for p in registros):
            messagebox.showerror("DNI REPETIDO", "Ese DNI ya fue registrado.")
            return

        persona = {
            "dni": dni,
            "paterno": paterno.upper(),
            "materno": materno.upper(),
            "nombres": nombres.upper()
        }
        registros.append(persona)

        tabla.insert(
            "", "end",
            values=(
                persona["dni"],
                persona["paterno"],
                persona["materno"],
                persona["nombres"]
            )
        )

        estado.config(text=f"REGISTROS INGRESADOS: {len(registros)} / 5")

        for entrada in entradas.values():
            entrada.delete(0, "end")

        entradas["dni"].focus()

        if len(registros) == 5:
            boton_buscar.config(state="normal", bg=VERDE)
            messagebox.showinfo(
                "LISTO",
                "Se completaron los cinco registros. Ya puede buscar por apellido paterno."
            )

    crear_boton(
        ventana, "+  REGISTRAR PERSONA", AZUL, registrar, 24
    ).pack(pady=7)

    boton_buscar = crear_boton(
        ventana, "CONTINUAR A LA BUSQUEDA", "#475569", menu_busqueda, 28
    )
    boton_buscar.pack(pady=5)

    if len(registros) < 5:
        boton_buscar.config(state="disabled")

    crear_boton(
        ventana, "VOLVER AL INICIO", "#475569", menu_inicio, 18
    ).pack(pady=5)


# ============================================================
# MENU DE BUSQUEDA
# ============================================================

def menu_busqueda():
    limpiar_ventana()
    crear_titulo("BUSCAR POR APELLIDO PATERNO")

    panel = tk.Frame(ventana, bg=PANEL, padx=35, pady=28)
    panel.pack(pady=45)

    tk.Label(
        panel,
        text="Escriba el apellido paterno que desea buscar:",
        font=("Segoe UI", 12),
        bg=PANEL,
        fg=BLANCO
    ).pack(pady=10)

    entrada = tk.Entry(
        panel,
        font=("Segoe UI", 15),
        width=27,
        justify="center",
        bg="#F1F5F9",
        fg="#111827",
        relief="flat"
    )
    entrada.pack(pady=10, ipady=6)
    entrada.focus()

    tk.Label(
        panel,
        text="La busqueda no distingue mayusculas de minusculas.",
        font=("Segoe UI", 9),
        bg=PANEL,
        fg=GRIS
    ).pack(pady=5)

    def aceptar():
        global apellido_buscar, indice, iteracion
        global coincidencias, animacion_activa

        apellido = entrada.get().strip()
        if not apellido:
            messagebox.showwarning("FALTA EL DATO", "Ingrese un apellido paterno.")
            return

        apellido_buscar = apellido.upper()
        indice = 0
        iteracion = 0
        coincidencias = []
        animacion_activa = False
        simulacion()

    crear_boton(
        panel, "▶  INICIAR BUSQUEDA", VERDE, aceptar, 25
    ).pack(pady=15)

    crear_boton(
        ventana, "VOLVER A REGISTROS", "#475569", menu_registro, 22
    ).pack(pady=8)


# ============================================================
# VENTANA DE SIMULACION
# ============================================================

def simulacion():
    limpiar_ventana()

    global tabla_personas, tabla_proceso
    global texto_indice, texto_iteracion, texto_progreso, texto_estado
    global boton_iniciar

    crear_titulo("SIMULACION ANIMADA POR APELLIDO PATERNO")

    tk.Label(
        ventana,
        text=f"APELLIDO A BUSCAR:  {apellido_buscar}",
        font=("Segoe UI", 13, "bold"),
        bg=FONDO,
        fg=AMARILLO
    ).pack(pady=(0, 7))

    tk.Label(
        ventana,
        text="BASE DE DATOS - REGISTROS PERSONALES",
        font=("Segoe UI", 10, "bold"),
        bg=FONDO,
        fg=CELESTE
    ).pack(pady=4)

    columnas = ("dni", "paterno", "materno", "nombres")
    tabla_personas = ttk.Treeview(
        ventana,
        columns=columnas,
        show="headings",
        height=5
    )

    for col, titulo, ancho in [
        ("dni", "DNI", 120),
        ("paterno", "APELLIDO PATERNO", 190),
        ("materno", "APELLIDO MATERNO", 190),
        ("nombres", "NOMBRES", 300)
    ]:
        tabla_personas.heading(col, text=titulo)
        tabla_personas.column(col, width=ancho, anchor="center")

    for i, persona in enumerate(registros):
        tabla_personas.insert(
            "", "end", iid=str(i),
            values=(
                persona["dni"],
                persona["paterno"],
                persona["materno"],
                persona["nombres"]
            )
        )

    tabla_personas.tag_configure("actual", background="#8A6500", foreground=BLANCO)
    tabla_personas.tag_configure("coincide", background="#087F5B", foreground=BLANCO)
    tabla_personas.tag_configure("no_coincide", background="#8F3045", foreground=BLANCO)
    tabla_personas.pack(padx=15, pady=6)

    indicadores = tk.Frame(ventana, bg=FONDO)
    indicadores.pack(pady=8)

    texto_indice = tk.Label(
        indicadores, text="INDICE: -",
        font=("Segoe UI", 10, "bold"), bg=PANEL_CLARO,
        fg=AZUL, width=18, pady=10
    )
    texto_indice.grid(row=0, column=0, padx=5)

    texto_iteracion = tk.Label(
        indicadores, text="ITERACION: 0",
        font=("Segoe UI", 10, "bold"), bg=PANEL_CLARO,
        fg=AMARILLO, width=18, pady=10
    )
    texto_iteracion.grid(row=0, column=1, padx=5)

    texto_progreso = tk.Label(
        indicadores, text="PROGRESO: 0 / 5",
        font=("Segoe UI", 10, "bold"), bg=PANEL_CLARO,
        fg=VERDE, width=18, pady=10
    )
    texto_progreso.grid(row=0, column=2, padx=5)

    texto_estado = tk.Label(
        ventana,
        text="LISTO PARA INICIAR LA BUSQUEDA",
        font=("Segoe UI", 11, "bold"),
        bg=FONDO,
        fg=BLANCO
    )
    texto_estado.pack(pady=5)

    tk.Label(
        ventana,
        text="PRUEBA DE ESCRITORIO - COMPARACIONES",
        font=("Segoe UI", 10, "bold"),
        bg=FONDO,
        fg=CELESTE
    ).pack(pady=(5, 3))

    tabla_proceso = ttk.Treeview(
        ventana,
        columns=("iteracion", "indice", "contenido", "comparacion", "resultado"),
        show="headings",
        height=5
    )

    for col, titulo, ancho in [
        ("iteracion", "ITERACION", 85),
        ("indice", "INDICE", 70),
        ("contenido", "CONTENIDO", 155),
        ("comparacion", "COMPARACION", 235),
        ("resultado", "RESULTADO", 125)
    ]:
        tabla_proceso.heading(col, text=titulo)
        tabla_proceso.column(col, width=ancho, anchor="center")

    tabla_proceso.pack(padx=12, pady=5)

    botones = tk.Frame(ventana, bg=FONDO)
    botones.pack(pady=12)

    boton_iniciar = crear_boton(
        botones, "▶  INICIAR SIMULACION", VERDE, iniciar_animacion, 23
    )
    boton_iniciar.grid(row=0, column=0, padx=6)

    crear_boton(
        botones, "NUEVA BUSQUEDA", AZUL, menu_busqueda, 19
    ).grid(row=0, column=1, padx=6)

    crear_boton(
        botones, "REGISTROS", MORADO, menu_registro, 14
    ).grid(row=0, column=2, padx=6)


# ============================================================
# INICIAR ANIMACION
# ============================================================

def iniciar_animacion():
    global indice, iteracion, coincidencias, animacion_activa

    if animacion_activa:
        return

    animacion_activa = True
    indice = 0
    iteracion = 0
    coincidencias = []

    for fila in tabla_proceso.get_children():
        tabla_proceso.delete(fila)

    for i in range(len(registros)):
        tabla_personas.item(str(i), tags=())

    texto_indice.config(text="INDICE: -")
    texto_iteracion.config(text="ITERACION: 0")
    texto_progreso.config(text="PROGRESO: 0 / 5")
    texto_estado.config(text="INICIANDO RECORRIDO...", fg=AMARILLO)
    boton_iniciar.config(state="disabled")

    ventana.after(500, recorrer)


# ============================================================
# BUSQUEDA SECUENCIAL ANIMADA
# ============================================================

def recorrer():
    global indice, iteracion, coincidencias

    if indice < len(registros):
        iteracion += 1
        persona = registros[indice]
        apellido_actual = persona["paterno"]

        texto_indice.config(text=f"INDICE: {indice}")
        texto_iteracion.config(text=f"ITERACION: {iteracion}")
        texto_progreso.config(text=f"PROGRESO: {iteracion} / 5")

        # Resaltar el registro que se esta evaluando.
        tabla_personas.item(str(indice), tags=("actual",))
        tabla_personas.selection_set(str(indice))
        tabla_personas.see(str(indice))

        texto_estado.config(
            text=f"COMPARANDO {apellido_buscar} CON {apellido_actual}",
            fg=AMARILLO
        )

        if apellido_buscar == apellido_actual:
            coincidencias.append({
                "indice": indice,
                "iteracion": iteracion,
                "persona": persona.copy()
            })

            tabla_personas.item(str(indice), tags=("coincide",))

            tabla_proceso.insert(
                "", "end",
                values=(
                    iteracion,
                    indice,
                    apellido_actual,
                    f"{apellido_buscar} == {apellido_actual}",
                    "ENCONTRADO"
                )
            )

            texto_estado.config(
                text="COINCIDENCIA ENCONTRADA - CONTINUANDO RECORRIDO",
                fg=VERDE
            )
        else:
            tabla_personas.item(str(indice), tags=("no_coincide",))

            tabla_proceso.insert(
                "", "end",
                values=(
                    iteracion,
                    indice,
                    apellido_actual,
                    f"{apellido_buscar} != {apellido_actual}",
                    "NO COINCIDE"
                )
            )

            texto_estado.config(
                text=f"{apellido_actual}: NO COINCIDE",
                fg=ROJO
            )

        indice += 1
        ventana.after(1100, recorrer)

    else:
        texto_estado.config(
            text="RECORRIDO COMPLETO - BUSQUEDA FINALIZADA",
            fg=CELESTE
        )
        ventana.after(700, resultado_final)


# ============================================================
# VENTANA DE RESULTADOS
# ============================================================

def resultado_final():
    resultado = tk.Toplevel(ventana)
    resultado.title("RESULTADO FINAL - BUSQUEDA SECUENCIAL")
    resultado.geometry("790x610")
    resultado.configure(bg=FONDO)
    resultado.resizable(False, False)

    if coincidencias:
        color = VERDE
        simbolo = "✓"
        titulo = "BUSQUEDA EXITOSA"
        mensaje = f"Se encontraron {len(coincidencias)} coincidencia(s)."
    else:
        color = ROJO
        simbolo = "✕"
        titulo = "APELLIDO NO ENCONTRADO"
        mensaje = f"No hay registros con el apellido {apellido_buscar}."

    tk.Label(
        resultado, text=simbolo,
        font=("Segoe UI", 48, "bold"), bg=FONDO, fg=color
    ).pack(pady=(8, 0))

    tk.Label(
        resultado, text=titulo,
        font=("Segoe UI", 20, "bold"), bg=FONDO, fg=color
    ).pack(pady=3)

    tk.Label(
        resultado, text=mensaje,
        font=("Segoe UI", 10), bg=FONDO, fg=BLANCO
    ).pack(pady=4)

    resumen = tk.Frame(resultado, bg=PANEL, padx=18, pady=12)
    resumen.pack(fill="x", padx=25, pady=10)

    tk.Label(
        resumen, text=f"APELLIDO BUSCADO: {apellido_buscar}",
        font=("Segoe UI", 11, "bold"), bg=PANEL, fg=AMARILLO
    ).pack(pady=3)

    tk.Label(
        resumen, text="REGISTROS RECORRIDOS: 5",
        font=("Segoe UI", 10, "bold"), bg=PANEL, fg=BLANCO
    ).pack(pady=3)

    tk.Label(
        resumen, text=f"COINCIDENCIAS: {len(coincidencias)}",
        font=("Segoe UI", 10, "bold"), bg=PANEL, fg=color
    ).pack(pady=3)

    tk.Label(
        resultado, text="CONTENIDO DE LOS REGISTROS ENCONTRADOS",
        font=("Segoe UI", 11, "bold"), bg=FONDO, fg=CELESTE
    ).pack(pady=6)

    contenedor = tk.Frame(resultado, bg=FONDO)
    contenedor.pack(fill="both", expand=True, padx=25)

    lienzo = tk.Canvas(
        contenedor, bg=FONDO, highlightthickness=0
    )
    barra = ttk.Scrollbar(
        contenedor, orient="vertical", command=lienzo.yview
    )
    interior = tk.Frame(lienzo, bg=FONDO)

    ventana_interior = lienzo.create_window(
        (0, 0), window=interior, anchor="nw", width=715
    )

    def actualizar_scroll(event):
        lienzo.configure(scrollregion=lienzo.bbox("all"))

    def ajustar_ancho(event):
        lienzo.itemconfigure(ventana_interior, width=event.width)

    interior.bind("<Configure>", actualizar_scroll)
    lienzo.bind("<Configure>", ajustar_ancho)
    lienzo.configure(yscrollcommand=barra.set)

    lienzo.pack(side="left", fill="both", expand=True)
    barra.pack(side="right", fill="y")

    if coincidencias:
        for numero, dato_encontrado in enumerate(coincidencias, start=1):
            persona = dato_encontrado["persona"]

            tarjeta = tk.Frame(
                interior, bg=PANEL, padx=15, pady=10
            )
            tarjeta.pack(fill="x", pady=6)

            tk.Label(
                tarjeta,
                text=f"COINCIDENCIA {numero}",
                font=("Segoe UI", 11, "bold"),
                bg=PANEL,
                fg=VERDE
            ).pack(anchor="w", pady=(0, 5))

            detalle = (
                f"DNI: {persona['dni']}     "
                f"APELLIDO PATERNO: {persona['paterno']}\n"
                f"APELLIDO MATERNO: {persona['materno']}     "
                f"NOMBRES: {persona['nombres']}\n"
                f"INDICE: {dato_encontrado['indice']}     "
                f"ITERACION: {dato_encontrado['iteracion']}"
            )

            tk.Label(
                tarjeta,
                text=detalle,
                justify="left",
                anchor="w",
                font=("Segoe UI", 9, "bold"),
                bg=PANEL,
                fg=BLANCO
            ).pack(anchor="w")
    else:
        tk.Label(
            interior,
            text="NO SE ENCONTRO NINGUN REGISTRO COINCIDENTE.",
            font=("Segoe UI", 11, "bold"),
            bg=FONDO,
            fg=ROJO
        ).pack(pady=25)

    crear_boton(
        resultado, "CERRAR RESULTADOS", AZUL, resultado.destroy, 23
    ).pack(pady=10)


# ============================================================
# EJECUTAR PROGRAMA
# ============================================================

configurar_estilos()
menu_inicio()
ventana.mainloop()
