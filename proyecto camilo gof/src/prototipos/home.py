# Prototipo: pantalla principal (version nueva en src/app/win_home.py)
import tkinter as tk

ventana = tk.Tk()
ventana.title("StudyLink")
ventana.geometry("1000x600")
ventana.configure(bg="white")

menu = tk.Frame(ventana, bg="#06162B", width=200)
menu.pack(side="left", fill="y")

contenido = tk.Frame(ventana, bg="white")
contenido.pack(side="right", expand=True, fill="both")

def limpiar():
    for elemento in contenido.winfo_children():
        elemento.destroy()

def inicio():
    limpiar()
    tk.Label(contenido, text="Bienvenido a StudyLink", font=("Arial", 25), bg="white").pack(pady=50)
    tk.Label(contenido, text="Aprende y comparte conocimientos", bg="white").pack()

def asesoria():
    limpiar()
    tk.Label(contenido, text="Solicitar asesoria", font=("Arial", 25), bg="white").pack(pady=50)
    tk.Label(contenido, text="Encuentra un tutor para tus materias", bg="white").pack()

def mis_asesorias():
    limpiar()
    tk.Label(contenido, text="Mis asesorias", font=("Arial", 25), bg="white").pack(pady=50)

def perfil():
    limpiar()
    tk.Label(contenido, text="Mi perfil", font=("Arial", 25), bg="white").pack(pady=50)
    tk.Label(contenido, text="Nombre: Estudiante", bg="white").pack()
    tk.Label(contenido, text="StudyCoins: 50", bg="white").pack()

tk.Label(menu, text="StudyLink", font=("Arial", 25), bg="#06162B", fg="white").pack(pady=30)

tk.Button(menu, text="Inicio", command=inicio).pack(pady=10)
tk.Button(menu, text="Solicitar asesoria", command=asesoria).pack(pady=10)
tk.Button(menu, text="Mis asesorias", command=mis_asesorias).pack(pady=10)
tk.Button(menu, text="Mi perfil", command=perfil).pack(pady=10)
tk.Button(menu, text="Salir", command=ventana.destroy).pack(pady=10)

inicio()

ventana.mainloop()
