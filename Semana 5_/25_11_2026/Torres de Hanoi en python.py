         self.animando = False
        self.realizar_movimiento(ori, des)
        if self.jugando:
            self.animando = True
            pausa = {"Lenta": 900, "Normal": 480, "Rapida": 220}[self.velocidad]
            self.programar(pausa, self.ejecutar_siguiente_auto)

    # ----------------------- MANUAL / SEGURIDAD ---------------
    def mostrar_manual(self):
        t = self.tema()
        win = tk.Toplevel(self.ventana)
        win.title("Manual de usuario - Torres de Hanoi")
        win.geometry("720x620")
        win.configure(bg=t["fondo"])
        win.transient(self.ventana)
        tk.Label(win, text="MANUAL DE USUARIO",
                 bg=t["fondo"], fg=t["acento"],
                 font=("Segoe UI", 22, "bold")).pack(pady=15)
        cuerpo = tk.Text(win, wrap="word", bg=t["panel"], fg=t["texto"],
                         insertbackground=t["texto"], relief="flat",
                         font=("Segoe UI", 11), padx=18, pady=15)
        cuerpo.pack(fill="both", expand=True, padx=18, pady=10)
        manual = (
            "OBJETIVO\nTrasladar todos los discos desde la torre A hasta la torre C.\n\n"
            "REGLAS\n1. Solo puedes mover un disco por turno.\n"
            "2. Solo se mueve el disco que esta arriba de una torre.\n"
            "3. Nunca coloques un disco grande encima de uno pequeno.\n\n"
            "COMO JUGAR\n1. Haz clic en la torre que contiene el disco que deseas mover.\n"
            "2. Haz clic en la torre de destino.\n"
            "3. Observa el contador y la prueba de escritorio.\n"
            "4. Usa PISTA para conocer un movimiento recomendado.\n"
            "5. Usa DESHACER para revertir un movimiento valido.\n\n"
            "ALGORITMO RECURSIVO\nPara mover n discos: mueve n-1 al auxiliar, mueve el disco mayor "
            "al destino y finalmente mueve n-1 sobre el disco mayor.\n\n"
            f"MINIMO DE MOVIMIENTOS\nM = 2^n - 1. Con {self.n} discos: {2**self.n-1} movimientos.\n"
        )
        cuerpo.insert("1.0", manual)
        cuerpo.config(state="disabled")
        self.boton(win, "CERRAR MANUAL", win.destroy, t["acento"]).pack(pady=10)

    def mostrar_seguridad(self):
        t = self.tema()
        win = tk.Toplevel(self.ventana)
        win.title("Seguridad y recomendaciones")
        win.geometry("600x470")
        win.configure(bg=t["fondo"])
        tk.Label(win, text="JUEGA CON SEGURIDAD",
                 bg=t["fondo"], fg="#FBBF24",
                 font=("Segoe UI", 20, "bold")).pack(pady=18)
        texto = (
            "Esta simulacion es educativa y no requiere instalaciones adicionales.\n\n"
            "• No cierres la ventana mientras se ejecuta una animacion.\n"
            "• Si el programa deja de responder, espera a que termine el movimiento.\n"
            "• No compartas datos personales: el juego no los necesita.\n"
            "• Usa el boton MENU para volver de forma ordenada.\n"
            "• Recuerda que los errores permitidos dependen de la dificultad.\n\n"
            "RECOMENDACION: empieza con 3 o 4 discos y aumenta la dificultad "
            "cuando comprendas la estrategia recursiva."
        )
        tk.Label(win, text=texto, bg=t["panel"], fg=t["texto"],
                 justify="left", anchor="nw", wraplength=530,
                 font=("Segoe UI", 11), padx=20, pady=20).pack(fill="both",
                 expand=True, padx=18, pady=8)
        self.boton(win, "ENTENDIDO", win.destroy, "#FBBF24").pack(pady=10)

    # ----------------------- RESULTADO ------------------------
    def mostrar_resultado(self, victoria):
        t = self.tema()
        win = tk.Toplevel(self.ventana)
        win.title("Resultado del desafio")
        win.geometry("600x500")
        win.configure(bg=t["fondo"])
        win.transient(self.ventana)
        titulo = "¡DESAFIO COMPLETADO!" if victoria else "FIN DEL INTENTO"
        color = "#A3E635" if victoria else "#FCA5A5"
        tk.Label(win, text=titulo, bg=t["fondo"], fg=color,
                 font=("Segoe UI", 24, "bold")).pack(pady=25)
        minimo = 2**self.n-1
        eficiencia = min(100, minimo/self.movimientos*100) if self.movimientos else 0
        resumen = (f"Discos: {self.n}\nMovimientos realizados: {self.movimientos}\n"
                   f"Minimo teorico: {minimo}\nErrores: {self.errores}\n"
                   f"Pistas utilizadas: {self.pistas_usadas}\n"
                   f"Eficiencia respecto al minimo: {eficiencia:.1f}%")
        tk.Label(win, text=resumen, bg=t["panel"], fg=t["texto"],
                 font=("Segoe UI", 13), justify="left", padx=28,
                 pady=22).pack(padx=35, fill="x")
        if victoria:
            tk.Label(win, text="La paciencia y la estrategia te llevaron a la meta.",
                     bg=t["fondo"], fg=t["secundario"],
                     font=("Segoe UI", 10, "italic")).pack(pady=12)
        botones = tk.Frame(win, bg=t["fondo"])
        botones.pack(pady=15)
        self.boton(botones, "REPETIR", lambda: [win.destroy(), self.iniciar_juego()],
                   "#A3E635").pack(side="left", padx=5)
        self.boton(botones, "CAMBIAR NIVEL", lambda: [win.destroy(), self.pantalla_inicio()],
                   t["acento"]).pack(side="left", padx=5)
        self.boton(botones, "MANUAL", self.mostrar_manual, "#FBBF24").pack(side="left", padx=5)
        self.boton(win, "VOLVER AL MENU", lambda: [win.destroy(), self.pantalla_inicio()],
                   "#FCA5A5", 22).pack(pady=4)

    def confirmar_menu(self):
        if messagebox.askyesno("Volver al menu", "¿Deseas salir de la partida actual?"):
            self.pantalla_inicio()

    def cerrar(self):
        self.cancelar_animaciones()
        self.ventana.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = TorresHanoi(root)
    root.protocol("WM_DELETE_WINDOW", app.cerrar)
    root.mainloop()




