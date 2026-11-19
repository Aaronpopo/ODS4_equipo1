# Prototipo: registro de cuenta (version nueva: open_form_registro en src/app/win_form.py)
import tkinter as tk
from tkinter import messagebox

ventana = tk.Tk()
ventana.title("Registro - StudyLink")
ventana.geometry("500x600")
ventana.configure(bg="white")

tk.Label(ventana, text="StudyLink", font=("Arial", 25, "bold"), bg="white").pack(pady=15)
tk.Label(ventana, text="Crear cuenta", font=("Arial", 18), bg="white").pack(pady=10)

def registrar():
    if nombre.get() == "" or apellidos.get() == "" or correo.get() == "" or contraseña.get() == "" or edad.get() == "" or institucion.get() == "" or nivel.get() == "":
        messagebox.showerror("Error", "Completa todos los campos.")
    else:
        messagebox.showinfo("Registro", "Cuenta creada correctamente.")

tk.Label(ventana, text="Nombre", bg="white").pack()
nombre = tk.Entry(ventana)
nombre.pack()

tk.Label(ventana, text="Apellidos", bg="white").pack()
apellidos = tk.Entry(ventana)
apellidos.pack()

tk.Label(ventana, text="Correo", bg="white").pack()
correo = tk.Entry(ventana)
correo.pack()

tk.Label(ventana, text="Contraseña", bg="white").pack()
contraseña = tk.Entry(ventana, show="*")
contraseña.pack()

tk.Label(ventana, text="Edad", bg="white").pack()
edad = tk.Entry(ventana)
edad.pack()

tk.Label(ventana, text="Institucion educativa", bg="white").pack()
institucion = tk.Entry(ventana)
institucion.pack()

tk.Label(ventana, text="Nivel educativo", bg="white").pack()
nivel = tk.StringVar()
tk.OptionMenu(ventana, nivel, "Secundaria", "Preparatoria", "Universidad").pack()

tk.Button(ventana, text="Crear cuenta", command=registrar, bg="#1D4D7A", fg="white").pack(pady=25)

ventana.mainloop()
