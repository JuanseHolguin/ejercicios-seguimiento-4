import tkinter as tk
from tkinter import ttk, messagebox


class Programador:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos


class EquipoMaraton:

    def __init__(self, nombre_equipo,
                 universidad,
                 lenguaje_programacion):

        self.nombre_equipo = nombre_equipo
        self.universidad = universidad
        self.lenguaje_programacion = lenguaje_programacion

        self.programadores = []
        self.tamano_equipo = 0

    def esta_lleno(self):
        return self.tamano_equipo == 3

    def agregar(self, programador):

        if self.esta_lleno():
            raise Exception(
                "El equipo ya tiene el máximo de 3 integrantes."
            )

        self.programadores.append(programador)
        self.tamano_equipo += 1

    @staticmethod
    def validar_campo(campo):

        if len(campo.strip()) == 0:
            raise Exception(
                "El campo no puede estar vacío."
            )

        if len(campo) > 20:
            raise Exception(
                "La longitud no puede superar 20 caracteres."
            )

        for caracter in campo:

            if caracter.isdigit():

                raise Exception(
                    "El campo no puede contener números."
                )


class Aplicacion:

    def __init__(self, ventana):

        self.ventana = ventana
        self.equipo = None

        ventana.title(
            "Maratón de Programación"
        )

        ventana.geometry("850x600")
        ventana.configure(bg="#ECF0F1")

        self.crear_interfaz()

    def crear_interfaz(self):

        titulo = tk.Label(
            self.ventana,
            text="MARATÓN DE PROGRAMACIÓN",
            font=("Arial", 20, "bold"),
            bg="#2C3E50",
            fg="white",
            pady=15
        )

        titulo.pack(fill="x")

        frame_equipo = tk.LabelFrame(
            self.ventana,
            text="Datos del Equipo",
            padx=15,
            pady=15,
            font=("Arial", 10, "bold")
        )

        frame_equipo.pack(
            fill="x",
            padx=20,
            pady=15
        )

        tk.Label(
            frame_equipo,
            text="Nombre del Equipo:"
        ).grid(row=0, column=0, sticky="w")

        self.txt_equipo = tk.Entry(
            frame_equipo,
            width=30
        )

        self.txt_equipo.grid(
            row=0,
            column=1,
            padx=10
        )

        tk.Label(
            frame_equipo,
            text="Universidad:"
        ).grid(row=1, column=0, sticky="w")

        self.txt_universidad = tk.Entry(
            frame_equipo,
            width=30
        )

        self.txt_universidad.grid(
            row=1,
            column=1,
            padx=10
        )

        tk.Label(
            frame_equipo,
            text="Lenguaje:"
        ).grid(row=2, column=0, sticky="w")

        self.txt_lenguaje = tk.Entry(
            frame_equipo,
            width=30
        )

        self.txt_lenguaje.grid(
            row=2,
            column=1,
            padx=10
        )

        tk.Button(
            frame_equipo,
            text="Crear Equipo",
            bg="#2980B9",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.crear_equipo
        ).grid(
            row=3,
            column=0,
            columnspan=2,
            pady=15
        )

        frame_programador = tk.LabelFrame(
            self.ventana,
            text="Registrar Programador",
            padx=15,
            pady=15,
            font=("Arial", 10, "bold")
        )

        frame_programador.pack(
            fill="x",
            padx=20,
            pady=10
        )

        tk.Label(
            frame_programador,
            text="Nombre:"
        ).grid(row=0, column=0)

        self.txt_nombre = tk.Entry(
            frame_programador,
            width=25
        )

        self.txt_nombre.grid(
            row=0,
            column=1,
            padx=10
        )

        tk.Label(
            frame_programador,
            text="Apellidos:"
        ).grid(row=0, column=2)

        self.txt_apellidos = tk.Entry(
            frame_programador,
            width=25
        )

        self.txt_apellidos.grid(
            row=0,
            column=3,
            padx=10
        )

        tk.Button(
            frame_programador,
            text="Añadir Integrante",
            bg="#27AE60",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.agregar_programador
        ).grid(
            row=1,
            column=0,
            columnspan=4,
            pady=15
        )

        self.lbl_cupos = tk.Label(
            self.ventana,
            text="Integrantes registrados: 0 / 3",
            font=("Arial", 11, "bold"),
            bg="#ECF0F1"
        )

        self.lbl_cupos.pack()
        

        estilo = ttk.Style()

        try:
            estilo.theme_use("clam")
        except:
            pass

        self.tabla = ttk.Treeview(
            self.ventana,
            columns=("Nombre", "Apellidos"),
            show="headings",
            height=10
        )

        self.tabla.heading(
            "Nombre",
            text="Nombre"
        )

        self.tabla.heading(
            "Apellidos",
            text="Apellidos"
        )

        self.tabla.column(
            "Nombre",
            width=250,
            anchor="center"
        )

        self.tabla.column(
            "Apellidos",
            width=350,
            anchor="center"
        )

        self.tabla.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

    def crear_equipo(self):

        try:

            EquipoMaraton.validar_campo(
                self.txt_equipo.get()
            )

            EquipoMaraton.validar_campo(
                self.txt_universidad.get()
            )

            EquipoMaraton.validar_campo(
                self.txt_lenguaje.get()
            )

            self.equipo = EquipoMaraton(
                self.txt_equipo.get(),
                self.txt_universidad.get(),
                self.txt_lenguaje.get()
            )

            self.tabla.delete(
                *self.tabla.get_children()
            )

            self.lbl_cupos.config(
                text="Integrantes registrados: 0 / 3"
            )

            messagebox.showinfo(
                "Correcto",
                "Equipo creado correctamente."
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def agregar_programador(self):

        try:

            if self.equipo is None:

                raise Exception(
                    "Primero debe crear el equipo."
                )

            EquipoMaraton.validar_campo(
                self.txt_nombre.get()
            )

            EquipoMaraton.validar_campo(
                self.txt_apellidos.get()
            )

            programador = Programador(
                self.txt_nombre.get(),
                self.txt_apellidos.get()
            )

            self.equipo.agregar(
                programador
            )

            self.tabla.insert(
                "",
                "end",
                values=(
                    programador.nombre,
                    programador.apellidos
                )
            )

            self.lbl_cupos.config(
                text=f"Integrantes registrados: {self.equipo.tamano_equipo} / 3"
            )

            self.txt_nombre.delete(
                0,
                tk.END
            )

            self.txt_apellidos.delete(
                0,
                tk.END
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