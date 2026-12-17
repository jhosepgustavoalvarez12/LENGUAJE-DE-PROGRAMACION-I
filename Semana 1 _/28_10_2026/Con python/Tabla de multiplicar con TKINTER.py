
import tkinter as tk
from tkinter import messagebox

def calcular():
    try:
        n = int(entrada.get())
        resultado.delete("1.0", tk.END)

        for i in range(1, 11):
            multiplicacion = n * i
            resultado.insert(tk.END, f"{n} x {i} = {multiplicacion}\n")

    except ValueError:
        messagebox.showerror("Error", "Ingrese un numero entero.")

ventana = tk.Tk()
ventana.title("Tabla de multiplicacion")
ventana.geometry("300x380")

titulo = tk.Label(ventana, text="TABLA DE MULTIPLICACION",
                  font=("Arial", 12, "bold"))
titulo.pack(pady=10)

etiqueta = tk.Label(ventana, text="Ingrese un numero entero:")
etiqueta.pack()

entrada = tk.Entry(ventana, justify="center")
entrada.pack(pady=5)

boton = tk.Button(ventana, text="Calcular tabla", command=calcular)
boton.pack(pady=10)

resultado = tk.Text(ventana, width=25, height=12)
resultado.pack(pady=5)

ventana.mainloop()