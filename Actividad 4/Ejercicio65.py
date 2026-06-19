import tkinter as tk
from tkinter import messagebox

# 1. Excepción propia (Regla del negocio)
class EdadInvalidaException(Exception):
    pass

# 2. Clase Vendedor con la lógica básica
class Vendedor:
    def __init__(self, nombre, apellidos, edad):
        if not nombre.strip() or not apellidos.strip():
            raise ValueError("El nombre y los apellidos no pueden estar vacíos.")
        
        if edad < 18:
            raise EdadInvalidaException("El vendedor debe ser mayor de 18 años.")
        if edad < 0 or edad > 120:
            raise EdadInvalidaException("La edad debe estar entre 0 y 120.")
        
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad

    def get_nombre_completo(self):
        return f"{self.nombre} {self.apellidos}"

# 3. Interfaz Gráfica sencilla y amplia
class VendedorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 6.5 - Registro Vendedor")
        
        # Un tamaño de ventana más grande y cómodo
        self.root.geometry("450x300")
        
        # Etiquetas y campos de texto centrados y con buen espaciado (pady)
        tk.Label(root, text="Nombre del Vendedor:").pack(pady=(20, 5))
        self.txt_nombre = tk.Entry(root, width=35)
        self.txt_nombre.pack()
        
        tk.Label(root, text="Apellidos del Vendedor:").pack(pady=(10, 5))
        self.txt_apellidos = tk.Entry(root, width=35)
        self.txt_apellidos.pack()
        
        tk.Label(root, text="Edad:").pack(pady=(10, 5))
        self.txt_edad = tk.Entry(root, width=15)
        self.txt_edad.pack()
        
        # Botón básico pero más ancho
        tk.Button(root, text="Registrar", width=15, command=self.registrar).pack(pady=25)

    def registrar(self):
        try:
            nombre = self.txt_nombre.get()
            apellidos = self.txt_apellidos.get()
            edad_texto = self.txt_edad.get()

            # Validar si dejaron la edad en blanco
            if not edad_texto.strip():
                raise ValueError("El campo de edad está vacío.")

            # Intentar convertir a entero
            edad = int(edad_texto)

            # Instanciar el objeto
            vendedor = Vendedor(nombre, apellidos, edad)

            # Mensaje de éxito
            messagebox.showinfo("Éxito", f"Vendedor registrado:\n{vendedor.get_nombre_completo()}")
            
            # Limpiar los campos
            self.txt_nombre.delete(0, tk.END)
            self.txt_apellidos.delete(0, tk.END)
            self.txt_edad.delete(0, tk.END)

        except ValueError as e:
            # Si el error es por intentar convertir letras a int
            if "invalid literal" in str(e):
                messagebox.showerror("Error", "Por favor, ingrese un número entero en la edad.")
            else:
                messagebox.showerror("Error", str(e))
        except EdadInvalidaException as e:
            # Si el error es de nuestra propia validación
            messagebox.showwarning("Advertencia", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = VendedorGUI(root)
    root.mainloop()