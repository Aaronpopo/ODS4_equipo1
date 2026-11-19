# Prototipo: solicitar asesoria (version nueva: Reservar en src/app/win_table.py)
import tkinter as tk
from tkinter import messagebox

ventana = tk.Tk()
ventana.title("Solicitar asesoria - StudyLink")
ventana.geometry("550x700")
ventana.configure(bg="white")

tk.Label(ventana, text="StudyLink", font=("Arial", 25, "bold"), bg="white").pack(pady=15)
tk.Label(ventana, text="Solicitar asesoria", font=("Arial", 18), bg="white").pack(pady=10)

tutores = {
    "Mariana Torres": "Matematicas",
    "Luis Ortega": "Fisica",
    "Daniela Ruiz": "Quimica",
    "Carlos Mendoza": "Programacion"
}

def mostrar_tutor(*args):
    tutor = seleccion_tutor.get()
    informacion.config(text="Especialidad: " + tutores[tutor])

def enviar():
    if seleccion_tutor.get() == "" or materia.get() == "" or tema.get() == "" or descripcion.get("1.0", "end").strip() == "" or fecha.get() == "" or modalidad.get() == "":
        messagebox.showerror("Error", "Completa todos los campos.")
    else:
        messagebox.showinfo("Solicitud", "Solicitud enviada correctamente.")

tk.Label(ventana, text="Selecciona un tutor", bg="white").pack()
seleccion_tutor = tk.StringVar()
tk.OptionMenu(ventana, seleccion_tutor, *tutores.keys(), command=mostrar_tutor).pack()

informacion = tk.Label(ventana, text="Especialidad del tutor", bg="white")
informacion.pack(pady=5)

tk.Label(ventana, text="Materia", bg="white").pack()
materia = tk.StringVar()
tk.OptionMenu(ventana, materia, "Matematicas", "Fisica", "Quimica", "Biologia", "Programacion", "Ingles").pack()

tk.Label(ventana, text="Tema que necesitas reforzar", bg="white").pack()
tema = tk.Entry(ventana)
tema.pack()

tk.Label(ventana, text="Describe tus dudas", bg="white").pack()
descripcion = tk.Text(ventana, height=4, width=40)
descripcion.pack()

tk.Label(ventana, text="Fecha solicitada", bg="white").pack()
fecha = tk.Entry(ventana)
fecha.pack()

tk.Label(ventana, text="Modalidad", bg="white").pack()
modalidad = tk.StringVar()
tk.OptionMenu(ventana, modalidad, "Presencial", "En linea").pack()

tk.Button(ventana, text="Enviar solicitud", command=enviar, bg="#1D4D7A", fg="white").pack(pady=20)

ventana.mainloop()
