        def ilus(padre, torres, n, titulo="", lifted=None, extra=None, ww=440, hh=240):
            fr = tk.Frame(padre, bg="#30285B")
            fr.pack(side="left", padx=6, pady=4)
            cv = tk.Canvas(fr, width=ww, height=hh, highlightthickness=2, highlightbackground="#9575CD")
            cv.pack()
            draw_scene(cv, ww, hh, tema, 0, n, torres, pieza, lifted=lifted)
            if extra:
                cv.create_text(ww / 2, 22, text=extra[0], font=F(14), fill=extra[1])
            tk.Label(fr, text=titulo, font=F(10), bg="#30285B", fg="#80DEEA", wraplength=ww).pack()

        def fila_ilus(caja):
            f = tk.Frame(caja, bg="#30285B")
            f.pack(pady=4)
            return f

        c1 = sec("1. 🎯 OBJETIVO DEL JUEGO",
                 "Traslada TODOS los discos de la torre A a la torre C usando la torre B como ayudante. "
                 "Gana quien lo logre con pocos errores y con la menor cantidad de movimientos posible.")
        f = fila_ilus(c1)
        ilus(f, [[4, 3, 2, 1], [], []], 4, "Al INICIO: todos los discos en A")
        ilus(f, [[], [], [4, 3, 2, 1]], 4, "Al FINAL: todos los discos en C")

        c2 = sec("2. 🗼 CONOCE LAS PIEZAS",
                 "• El disco 1 es el más pequeño y el 8 el más grande (el número está escrito en cada disco).\n"
                 "• Torre A = salida · Torre B = auxiliar · Torre C = meta.\n"
                 "• Puedes cambiar el TEMA (Espacio, Océano, Reino Dulce) y el ESTILO de piezas (Arcoíris, Madera, Cristal) en el menú.")
        f = fila_ilus(c2)
        ilus(f, [[3, 2, 1], [2], []], 3, "Los discos grandes están abajo, los pequeños arriba")

        c3 = sec("3. 📏 LAS TRES REGLAS DE ORO", "")
        tk.Label(c3, text="REGLA 1: mueve un solo disco a la vez.\nREGLA 2: solo puedes tomar el disco de ARRIBA de una torre.\n"
                          "REGLA 3: jamás pongas un disco grande sobre uno más pequeño (eso cuenta como ERROR).",
                 font=F(11), bg="#30285B", fg="white", justify="left").pack(anchor="w", padx=12, pady=4)
        f = fila_ilus(c3)
        ilus(f, [[3, 2], [], []], 3, "REGLA 1 y 2: solo el disco de arriba se levanta", lifted=0, extra=("☝ UNO A LA VEZ", "#FFEB3B"))
        ilus(f, [[], [3], [2, 1]], 3, "✔ CORRECTO: pequeño sobre grande", extra=("✔ PERMITIDO", "#00E676"))
        f = fila_ilus(c3)
        ilus(f, [[1, 3], [], []], 3, "✘ ERROR: grande sobre pequeño", extra=("✘ NO PERMITIDO", "#FF5252"))

        c4 = sec("4. 🎮 CONTROLES (teclado y mouse)", "")
        grid = tk.Frame(c4, bg="#30285B")
        grid.pack(padx=12, pady=6, anchor="w")
        teclas = [("← →", "Mover el cursor amarillo entre torres"),
                  ("ESPACIO / ENTER / ↑", "Tomar el disco superior · soltarlo en la torre del cursor"),
                  ("1 2 3  ó  A B C", "Elegir una torre directamente"),
                  ("↓ / ESC", "Cancelar la selección"),
                  ("H", "Pista (te dice el siguiente movimiento)"),
                  ("G", "Ayuda transparente (un disco fantasma hace el movimiento)"),
                  ("Z / ⌫", "Deshacer el último movimiento"),
                  ("T", "Tutorial animado con 3 discos"),
                  ("P", "Prueba de escritorio"),
                  ("M", "Este manual"),
                  ("🖱 CLIC", "Haz clic sobre una torre o usa los botones TORRE A/B/C")]
        for i, (k, d) in enumerate(teclas):
            tk.Label(grid, text=k, font=("Consolas", 11, "bold"), bg="#FFF3C4", fg="#333", relief="raised", bd=3,
                     width=22).grid(row=i, column=0, padx=6, pady=3)
            tk.Label(grid, text=d, font=F(11, False), bg="#30285B", fg="white", anchor="w").grid(row=i, column=1, sticky="w")

        c5 = sec("5. 🎬 CÓMO SE HACE UN MOVIMIENTO (paso a paso)",
                 "PASO 1: Mira dónde está el disco que quieres mover.\n"
                 "PASO 2: Lleva el cursor (flechas) a esa torre y pulsa ESPACIO: el disco SUBE.\n"
                 "PASO 3: Lleva el cursor a la torre destino y pulsa ESPACIO otra vez.\n"
                 "PASO 4: El disco viaja por el aire y baja suavemente. ¡Espera a que termine!\n"
                 "PASO 5: Si te equivocas, el juego te avisa y cuenta un error. Para arrepentirte antes, pulsa ESC.")
        f = fila_ilus(c5)
        ilus(f, [[3, 2, 1], [], []], 3, "Paso 2: disco 1 levantado", lifted=0)
        ilus(f, [[3, 2], [1], []], 3, "Paso 4: el disco 1 ya está en B")

        c6 = sec("6. 🚦 DIFICULTADES", "")
        for nom, cfg in DIF.items():
            p = "Pistas ilimitadas" if cfg["pistas"] is None else f"{cfg['pistas']} pistas"
            tk.Label(c6, text=f"  {nom.upper():10s} → {p} · máximo {cfg['errores']} errores · {cfg['desc']}",
                     font=F(11), bg=cfg["color"], fg="white", anchor="w").pack(fill="x", padx=12, pady=2)
        tk.Label(c6, text="Al agotar los errores permitidos la partida termina. La dificultad se elige antes de jugar.",
                 font=F(10, False), bg="#30285B", fg="white").pack(pady=6)

        sec("7. 💡 PISTAS Y AYUDAS",
            "• PISTA: dibuja una flecha dorada que indica qué disco mover y a dónde (calculado con el camino óptimo).\n"
            "• AYUDA TRANSPARENTE: un disco fantasma hace el movimiento recomendado sin tocar tu tablero.\n"
            "• Ambas gastan una pista (excepto en Fácil, donde son ilimitadas).\n"
            "• TUTORIAL: ejemplo pequeño de 3 discos explicado paso a paso con la recursión.\n"
            "• DESHACER: vuelve atrás un movimiento (no devuelve errores ni pistas).\n"
            "• Si fallas varias veces seguidas, el juego te recuerda que puedes pedir ayuda.")

        sec("8. 📋 PRUEBA DE ESCRITORIO",
            "Abajo del tablero hay una tabla que registra cada movimiento: paso, disco, origen, destino y resultado "
            "(también los errores). El botón «PRUEBA ESCRITORIO» abre una ventana grande con 3 pestañas: tus movimientos, "
            "la solución recursiva completa con el estado de cada torre en cada paso, y el algoritmo explicado.")

        c9 = sec("9. 🧠 EL ALGORITMO RECURSIVO Y LA FÓRMULA",
                 "hanoi(n, origen, destino, auxiliar):\n"
                 "   si n = 0 → terminar\n"
                 "   hanoi(n-1, origen, auxiliar, destino)\n"
                 "   mover disco n de origen a destino\n"
                 "   hanoi(n-1, auxiliar, destino, origen)\n\n"
                 "Movimientos mínimos:  M = 2ⁿ − 1\n"
                 "Truco: el disco 1 siempre se mueve cada dos jugadas. Si n es impar empieza moviéndolo hacia C; "
                 "si n es par, hacia B.")
        tabla = tk.Frame(c9, bg="#30285B")
        tabla.pack(pady=4)
        for n in range(1, 9):
            tk.Label(tabla, text=f"{n} discos\n{2 ** n - 1}", font=F(10), bg=RAINBOW[n % 7], fg="#222", width=9,
                     bd=2, relief="ridge").grid(row=0, column=n - 1, padx=2)

        sec("10. 🛡 SEGURIDAD Y BIENESTAR",
            "• Descansa 5 minutos cada 30 minutos de juego y mira lejos de la pantalla.\n"
            "• Mantén buena postura y una distancia cómoda con la pantalla.\n"
            "• El sonido usa pitidos que pueden ser fuertes: baja el volumen o desactiva MÚSICA / EFECTOS.\n"
            "• Los fuegos artificiales y las animaciones tienen destellos: si te molestan, no mires la pantalla de victoria.\n"
            "• Si eres menor de edad, juega acompañado de un adulto y respeta tus tiempos de estudio y descanso.\n"
            "• No cierres la ventana a mitad de partida: el progreso no se guarda.\n"
            "• Lee siempre el mensaje de error antes de volver a intentar. Perder también enseña.")

        sec("11. 🏆 CONSEJOS PARA GANAR",
            "• Planifica antes de mover: piensa en dónde terminará el disco más grande.\n"
            "• Mueve el disco 1 siguiendo siempre la misma dirección.\n"
            "• Usa el TUTORIAL con 3 discos para entender el patrón antes de subir de nivel.\n"
            "• Compara tu total de movimientos con el mínimo teórico 2ⁿ − 1. ¡3 estrellas si lo igualas!")
        self.btn(body, "✅ ENTENDIDO - CERRAR", "#36B86B", w.destroy, 30).pack(pady=14)


if __name__ == "__main__":
    ventana = tk.Tk()
    Hanoi(ventana)
    ventana.mainloop()

    
