import tkinter as tk
from tkinter import ttk, messagebox
from app import datos
from app.estilos import C2, BLANCO, aplicar_paleta, limpiar, poner_logo
from app.win_form import open_form_registro


def open_win_login(root, al_entrar):
    limpiar(root)
    root.title("StudyLink - Iniciar sesión")
    root.geometry("460x740")
    root.minsize(420, 700)
    aplicar_paleta(root, C2)

    card = ttk.Frame(root, padding=(34, 30))
    card.pack(expand=True, padx=24, pady=24)

    logo = poner_logo(card, 5, bg=BLANCO)
    if logo is not None:
        logo.pack(pady=(0, 8))
    ttk.Label(card, text="StudyLink", style="Titulo.TLabel").pack()
    ttk.Label(card, text="Coordina asesorías entre estudiantes", style="Sub.TLabel")\
        .pack(pady=(0, 18))

    ttk.Label(card, text="Correo").pack(anchor="w")
    ent_correo = ttk.Entry(card, width=32)
    ent_correo.pack(fill="x", pady=(2, 10))

    ttk.Label(card, text="Contraseña").pack(anchor="w")
    ent_contra = ttk.Entry(card, show="*")
    ent_contra.pack(fill="x", pady=(2, 14))

    ttk.Label(card, text="Entrar como:").pack(anchor="w")
    perfil = tk.StringVar(value="Alumno")
    for p in ("Alumno", "Tutor par", "Profesor"):
        ttk.Radiobutton(card, text=p, value=p, variable=perfil).pack(anchor="w", padx=8)

    def entrar():
        correo = ent_correo.get().strip().lower()
        contra = ent_contra.get().strip()
        if "@" not in correo or "." not in correo:
            messagebox.showerror("Error", "Escribe un correo válido.")
            return
        if len(contra) < 4:
            messagebox.showerror("Error", "La contraseña debe tener al menos 4 caracteres.")
            return

        nombre = ""
        for c in datos.cuentas:
            if c["correo"] == correo:
                if c["contra"] != contra:
                    messagebox.showerror("Error", "Contraseña incorrecta.")
                    return
                nombre = c["nombre"]
        if nombre == "":
            # si no esta registrado usamos lo de antes del @
            nombre = correo.split("@")[0].replace(".", " ").title()

        if perfil.get() == "Profesor" and not correo.endswith("@tec.mx"):
            messagebox.showerror("Error", "Para entrar como profesor usa tu correo institucional.")
            return

        datos.usuario["nombre"] = nombre
        datos.usuario["correo"] = correo
        datos.usuario["perfil"] = perfil.get()
        datos.usuario["recordado"] = False
        datos.preparar_sesion()
        al_entrar()

    ttk.Button(card, text="Entrar", command=entrar).pack(fill="x", pady=(20, 0))
    ent_contra.bind("<Return>", lambda e: entrar())

    link = ttk.Label(card, text="¿No tienes cuenta? Crear cuenta", style="Link.TLabel",
                     cursor="hand2")
    link.pack(pady=(14, 0))
    link.bind("<Button-1>", lambda e: open_form_registro(root))

    ttk.Label(card, text="Prueba: armando@tec.mx / 1234", style="Chico.TLabel")\
        .pack(pady=(14, 0))

    ent_correo.focus()
