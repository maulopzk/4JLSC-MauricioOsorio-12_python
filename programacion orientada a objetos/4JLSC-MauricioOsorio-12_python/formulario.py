import tkinter as tk
from tkinter import messagebox
from validaciones import Registro, Validaciones
from registroBD import RegistroBD

class FormularioApp(tk.Tk):

    def __init__(self, baseDatos: RegistroBD, salida_archivo="4JLIDTS2025.txt"):
        super().__init__()
        self.title("Formulario de Registro en Python (POO)")
        self.geometry("350x520")

        self.baseDatos = baseDatos
        self.salida_archivo = salida_archivo
        self.validaciones = Validaciones()
        self.id_paciente = tk.StringVar()
        self.nombre = tk.StringVar()
        self.apellido = tk.StringVar()
        self.edad = tk.StringVar()
        self.estatura = tk.StringVar()
        self.telefono = tk.StringVar()
        self.genero = tk.IntVar(value=0)

        self.construirVentana()

    def construirVentana(self):
        pad = {"padx": 8, "pady": 4}
        tk.Label(self, text="Id del paciente:").pack(**pad)
        tk.Entry(self, textvariable=self.id_paciente).pack(**pad)
        tk.Label(self, text="Nombre:").pack(**pad)
        tk.Entry(self, textvariable=self.nombre).pack(**pad)
        tk.Label(self, text="Apellidos:").pack(**pad)
        tk.Entry(self, textvariable=self.apellido).pack(**pad)
        tk.Label(self, text="Telefono (10 digitos):").pack(**pad)
        tk.Entry(self, textvariable=self.telefono).pack(**pad)
        tk.Label(self, text="Estatura (cm):").pack(**pad)
        tk.Entry(self, textvariable=self.estatura).pack(**pad)
        tk.Label(self, text="Edad:").pack(**pad)
        tk.Entry(self, textvariable=self.edad).pack(**pad)
        tk.Label(self, text="Genero:").pack(**pad)

        tk.Radiobutton(self, text="Masculino", variable=self.genero, value=1).pack(**pad)
        tk.Radiobutton(self, text="Femenino", variable=self.genero, value=2).pack(**pad)
        tk.Button(self, text="Guardar", command=self.guardar).pack(**pad)
        tk.Button(self, text="Borrar Campos", command=self.limpiar_campos).pack(**pad)

    def limpiar_campos(self):
        self.id_paciente.set("")
        self.nombre.set("")
        self.apellido.set("")
        self.telefono.set("")
        self.estatura.set("")
        self.edad.set("")
        self.genero.set(0)

    def leer_campos(self):

        id_paciente = self.id_paciente.get().strip()
        nombre = self.nombre.get().strip()
        apellido = self.apellido.get().strip()
        edad = self.edad.get().strip()
        estatura = self.estatura.get().strip()
        telefono = self.telefono.get().strip()
        genero = "Masculino" if self.genero.get() == 1 else "Femenino" if self.genero.get() == 2 else ""

        return id_paciente,nombre, apellido, telefono, estatura,edad, genero

    def validar(self,id_paciente,nombre, apellido,telefono, estatura,edad,genero) -> bool:
        if(len(id_paciente)<1):
            messagebox.showerror("Error", "Por favor, ingrese dato numerico entero.")
            return False
        if not self.validaciones.texto_valido(nombre):
            messagebox.showerror("Error", "Nombre invalido (solo letras y espacios).")
            return False
        if not self.validaciones.texto_valido(apellido):
            messagebox.showerror("Error", "Apellido invalidos (solo letras y espacios).")
            return False
        if not self.validaciones.entero_valido(edad):
            messagebox.showerror("Error Edad", "Valor de edad equivocado.")
            return False
        if not self.validaciones.decimal_valido(estatura):
            messagebox.showerror("Error", "Estatura invalida (usa numeros).")
            return False
        if not self.validaciones.telefono_valido(telefono):
            messagebox.showerror("Error", "Telefono invalido (10 digitos numericos).")
            return False
        if not genero:
            messagebox.showerror("Error", "Selecciona un genero.")
            return False
        return True

    def escribir_archivoTXT(self, datos: str):
        with open(self.salida_archivo, "a", encoding="utf-8") as f:
            f.write(datos + "\n\n")

    def guardar(self):
        
        id,nombres, apellido,telefono,estatura,edad, genero = self.leer_campos()
        #def __init__(self,nombre,apellidos,telefono,estatura,edad,genero,id_paciente):
        valores_insertar = Registro(
            
            nombre=nombres,
            apellidos=apellido,
            telefono=telefono,
            estatura=float(estatura),
            edad=int(edad),
            genero=genero,
            id_paciente=int(id)
        )

        if not self.validar(id,nombres, apellido,telefono, estatura, edad, genero):
            return

        datos_texto = (
            f"Nombre: {valores_insertar.nombre}\n"
            f"Apellido: {valores_insertar.apellidos}\n"
            f"Telefono: {valores_insertar.telefono}\n"
            f"Estatura: {valores_insertar.estatura} cm\n"
            f"Edad: {valores_insertar.edad} anios\n"
            f"Genero: {valores_insertar.genero}"
            f"id_paciente: {valores_insertar.id_paciente}"
        )

        try:
            self.escribir_archivoTXT(datos_texto)
        except Exception as ex:
            messagebox.showerror("Error Archivo", f"No fue posible escribir el archivo:\n{ex}")
            return

        try:
            self.baseDatos.insertar(valores_insertar)
        except Exception as err:
            messagebox.showerror("Error BD", f"Error al insertar los datos:\n{err}")
            return

        messagebox.showinfo("Informacion", "Datos guardados con exito.")
        self.limpiar_campos()


if __name__ == "__main__":
    InfoBaseDatos = RegistroBD(
        host="localhost",
        port=3306,
        user="root",
        password="1234",
        database="paciente"
    )
    app = FormularioApp(InfoBaseDatos)
    app.mainloop()