import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText


class LectorArchivo:

    @staticmethod
    def leer(ruta):

        try:

            with open(
                ruta,
                "r",
                encoding="utf-8"
            ) as archivo:

                return archivo.read()

        except FileNotFoundError:

            raise Exception(
                "El archivo no existe."
            )

        except PermissionError:

            raise Exception(
                "No tiene permisos para abrir el archivo."
            )

        except Exception as e:

            raise Exception(
                f"Error al leer el archivo:\n{e}"
            )

    @staticmethod
    def leer_mayusculas(ruta):

        try:

            with open(
                ruta,
                "r",
                encoding="utf-8"
            ) as archivo:

                return archivo.read().upper()

        except FileNotFoundError:

            raise Exception(
                "El archivo no existe."
            )

        except PermissionError:

            raise Exception(
                "No tiene permisos para abrir el archivo."
            )

        except Exception as e:

            raise Exception(
                f"Error al leer el archivo:\n{e}"
            )


class Aplicacion:

    def __init__(self, ventana):

        self.ventana = ventana

        ventana.title(
            "Ejercicio 6.8 - Lectura de Archivos"
        )

        ventana.geometry("950x650")
        ventana.configure(bg="#ECF0F1")

        self.crear_interfaz()

    def crear_interfaz(self):

        titulo = tk.Label(
            self.ventana,
            text="LECTOR DE ARCHIVOS DE TEXTO",
            bg="#2C3E50",
            fg="white",
            font=("Arial", 18, "bold"),
            pady=15
        )

        titulo.pack(fill="x")

        barra = tk.Frame(
            self.ventana,
            bg="#ECF0F1"
        )

        barra.pack(
            fill="x",
            padx=15,
            pady=15
        )

        btn_abrir = tk.Button(
            barra,
            text="Mostrar Archivo",
            bg="#2980B9",
            fg="white",
            font=("Arial", 10, "bold"),
            width=18,
            command=self.mostrar_archivo
        )

        btn_abrir.pack(
            side="left",
            padx=5
        )

        btn_mayusculas = tk.Button(
            barra,
            text="Convertir a MAYÚSCULAS",
            bg="#27AE60",
            fg="white",
            font=("Arial", 10, "bold"),
            width=22,
            command=self.mostrar_mayusculas
        )

        btn_mayusculas.pack(
            side="left",
            padx=5
        )

        self.lbl_ruta = tk.Label(
            barra,
            text="Ningún archivo seleccionado",
            bg="#ECF0F1",
            anchor="w"
        )

        self.lbl_ruta.pack(
            side="left",
            padx=15
        )

        self.area_texto = ScrolledText(
            self.ventana,
            font=("Consolas", 11)
        )

        self.area_texto.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    def mostrar_archivo(self):

        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo",
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Todos los archivos", "*.*")
            ]
        )

        if not ruta:
            return

        try:

            contenido = LectorArchivo.leer(
                ruta
            )

            self.lbl_ruta.config(
                text=ruta
            )

            self.area_texto.delete(
                "1.0",
                tk.END
            )

            self.area_texto.insert(
                tk.END,
                contenido
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def mostrar_mayusculas(self):

        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo",
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Todos los archivos", "*.*")
            ]
        )

        if not ruta:
            return

        try:

            contenido = LectorArchivo.leer_mayusculas(
                ruta
            )

            self.lbl_ruta.config(
                text=ruta
            )

            self.area_texto.delete(
                "1.0",
                tk.END
            )

            self.area_texto.insert(
                tk.END,
                contenido
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


if __name__ == "__main__":

    ventana = tk.Tk()

    Aplicacion(
        ventana
    )

    ventana.mainloop()