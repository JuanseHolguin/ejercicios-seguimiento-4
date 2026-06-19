import tkinter as tk
from tkinter import messagebox
import math

class CalculosNumericosGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 6.6 - Cálculos")
        self.root.geometry("300x150")

        tk.Label(root, text="Ingrese un número:").pack(pady=5)
        self.txt_numero = tk.Entry(root)
        self.txt_numero.pack(pady=5)

        tk.Button(root, text="Calcular Logaritmo y Raíz", command=self.calcular).pack(pady=10)

    def calcular(self):
        try:
            numero = float(self.txt_numero.get())
            logaritmo = math.log(numero)
            raiz = math.sqrt(numero)
            
            mensaje = f"Logaritmo: {logaritmo:.4f}\nRaíz Cuadrada: {raiz:.4f}"
            messagebox.showinfo("Resultados", mensaje)
            
        except ValueError as e:
            if "math domain error" in str(e):
                messagebox.showerror("Error Matemático", "El número no puede ser negativo o cero para estas operaciones.")
            else:
                messagebox.showerror("Error de Formato", "Por favor, ingrese un valor numérico válido.")
        except Exception as e:
            messagebox.showerror("Error General", f"Ha ocurrido un error inesperado: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculosNumericosGUI(root)
    root.mainloop()