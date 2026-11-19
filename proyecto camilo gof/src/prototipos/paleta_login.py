# Prototipo: paleta del formulario de inicio de sesion (version nueva en src/app/estilos.py)
import tkinter as tk
from tkinter import ttk, messagebox

C1, C2, C3, C4 = "#06162B", "#0B2A4A", "#1D4D7A", "#8FB3C7"
BLANCO = "#FFFFFF"


def aplicar_paleta(win):
    win.configure(bg=C2)
    st = ttk.Style(win)
    st.theme_use("clam")
    st.configure(".", background=BLANCO, foreground=C1, font=("Segoe UI", 11))

    st.configure("Titulo.TLabel", font=("Segoe UI", 22, "bold"))
    st.configure("Sub.TLabel", foreground=C3)
    st.configure("Link.TLabel", foreground=C3, font=("Segoe UI", 10, "underline"))

    st.configure("TEntry", fieldbackground=BLANCO, foreground=C1, insertcolor=C1,
                 padding=8, bordercolor=C4, lightcolor=C4, darkcolor=C4)
    st.map("TEntry", bordercolor=[("focus", C3)],
           lightcolor=[("focus", C3)], darkcolor=[("focus", C3)])

    st.configure("TButton", background=C3, foreground=BLANCO, padding=12,
                 font=("Segoe UI", 11, "bold"),
                 bordercolor=C3, lightcolor=C3, darkcolor=C3)
    st.map("TButton", background=[("active", C2)], bordercolor=[("active", C2)],
           lightcolor=[("active", C2)], darkcolor=[("active", C2)])

    st.configure("Sec.TButton", background=BLANCO, foreground=C3, padding=10,
                 bordercolor=C3, lightcolor=BLANCO, darkcolor=BLANCO)
    st.map("Sec.TButton", background=[("active", C4)], foreground=[("active", C1)],
           bordercolor=[("active", C3)], lightcolor=[("active", C4)],
           darkcolor=[("active", C4)])
