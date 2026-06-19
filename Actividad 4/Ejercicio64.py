import tkinter as tk
from tkinter import messagebox

class PruebaExcepcionesGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 6.4 - Excepciones")
        self.root.geometry("300x150")

        tk.Label(root, text="Prueba de Excepciones Básicas").pack(pady=10)

        tk.Button(root, text="Forzar División por Cero", command=self.division_cero).pack(pady=5)
        tk.Button(root, text="Forzar Objeto Nulo", command=self.objeto_nulo).pack(pady=5)

    def division_cero(self):
        try:
            cociente = 10000 / 0
        except ZeroDivisionError:
            messagebox.showerror("Error", "¡División por cero capturada!")
        finally:
            print("Bloque finally ejecutado (División)")

    def objeto_nulo(self):
        try:
            objeto = None
            objeto.toString() 
        except AttributeError:
            messagebox.showerror("Error", "¡Objeto nulo capturado (AttributeError)!")
        finally:
            print("Bloque finally ejecutado (Objeto)")

if __name__ == "__main__":
    root = tk.Tk()
    app = PruebaExcepcionesGUI(root)
    root.mainloop()