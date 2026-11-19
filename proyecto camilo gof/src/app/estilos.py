import tkinter as tk
from tkinter import ttk
from pathlib import Path

# <repo>/assets/logo.png (500x500)
RUTA_LOGO = Path(__file__).resolve().parents[2] / "assets" / "logo.png"

# paleta del equipo
C1, C2, C3, C4 = "#06162B", "#0B2A4A", "#1D4D7A", "#8FB3C7"
BLANCO = "#FFFFFF"
GRIS = "#EEF3F7"
VERDE = "#3BA55C"
ROJO = "#D9534F"


def aplicar_paleta(win, fondo=BLANCO):
    win.configure(bg=fondo)
    st = ttk.Style(win)
    st.theme_use("clam")
    st.configure(".", background=BLANCO, foreground=C1, font=("Segoe UI", 11))

    st.configure("Titulo.TLabel", font=("Segoe UI", 20, "bold"))
    st.configure("Sub.TLabel", foreground=C3)
    st.configure("Chico.TLabel", foreground=C3, font=("Segoe UI", 9))
    st.configure("Link.TLabel", foreground=C3, font=("Segoe UI", 10, "underline"))
    st.configure("Gris.TFrame", background=GRIS)
    st.configure("TSeparator", background=C4)

    st.configure("TEntry", fieldbackground=BLANCO, foreground=C1, insertcolor=C1,
                 padding=6, bordercolor=C4, lightcolor=C4, darkcolor=C4)
    st.map("TEntry", bordercolor=[("focus", C3)],
           lightcolor=[("focus", C3)], darkcolor=[("focus", C3)])
    st.configure("TCombobox", fieldbackground=BLANCO, padding=5, bordercolor=C4,
                 arrowcolor=C3, lightcolor=C4, darkcolor=C4)
    st.map("TCombobox", fieldbackground=[("readonly", BLANCO)],
           selectbackground=[("readonly", BLANCO)], selectforeground=[("readonly", C1)])
    st.configure("TSpinbox", fieldbackground=BLANCO, padding=5, bordercolor=C4,
                 arrowcolor=C3, lightcolor=C4, darkcolor=C4)

    st.configure("TButton", background=C3, foreground=BLANCO, padding=8,
                 font=("Segoe UI", 10, "bold"),
                 bordercolor=C3, lightcolor=C3, darkcolor=C3)
    st.map("TButton", background=[("active", C2), ("disabled", C4)],
           bordercolor=[("active", C2)], lightcolor=[("active", C2)],
           darkcolor=[("active", C2)])

    st.configure("Sec.TButton", background=BLANCO, foreground=C3, padding=6,
                 bordercolor=C3, lightcolor=BLANCO, darkcolor=BLANCO)
    st.map("Sec.TButton", background=[("active", C4)], foreground=[("active", C1)],
           bordercolor=[("active", C3)], lightcolor=[("active", C4)],
           darkcolor=[("active", C4)])

    st.configure("TCheckbutton", background=BLANCO, indicatorcolor=BLANCO)
    st.map("TCheckbutton", background=[("active", GRIS)],
           indicatorcolor=[("selected", C3)])
    st.configure("TRadiobutton", background=BLANCO, indicatorcolor=BLANCO)
    st.map("TRadiobutton", background=[("active", GRIS)],
           indicatorcolor=[("selected", C3)])

    st.configure("TNotebook", background=BLANCO, bordercolor=C4)
    st.configure("TNotebook.Tab", background=GRIS, foreground=C3, padding=(14, 6),
                 font=("Segoe UI", 10, "bold"))
    st.map("TNotebook.Tab", background=[("selected", C3)],
           foreground=[("selected", BLANCO)])

    st.configure("Treeview", background=BLANCO, fieldbackground=BLANCO,
                 rowheight=26, font=("Segoe UI", 10))
    st.configure("Treeview.Heading", background=C2, foreground=BLANCO,
                 font=("Segoe UI", 10, "bold"))
    st.map("Treeview.Heading", background=[("active", C3)])
    st.map("Treeview", background=[("selected", C3)], foreground=[("selected", BLANCO)])

    st.configure("Vertical.TScrollbar", background=C4, troughcolor=BLANCO,
                 bordercolor=BLANCO, arrowcolor=C1, lightcolor=C4, darkcolor=C4)


def encabezado(win, titulo):
    # el "StudyLink" de arriba + panel blanco con titulo (como en el form de certificados)
    tk.Label(win, text="StudyLink", bg=win["bg"], fg=C2 if win["bg"] == BLANCO else BLANCO,
             font=("Segoe UI", 16, "bold")).pack(pady=(14, 6))
    panel = ttk.Frame(win, padding=(26, 20))
    panel.pack(fill="both", expand=True, padx=20, pady=(0, 20))
    ttk.Label(panel, text=titulo, style="Titulo.TLabel").pack(anchor="w")
    ttk.Separator(panel).pack(fill="x", pady=(8, 14))
    return panel


def cargar_logo(master, reduccion=1):
    # reduccion=5 -> 100px, 8 -> 62px, etc. Si no esta el archivo regresa None
    if not RUTA_LOGO.exists():
        return None
    img = tk.PhotoImage(master=master, file=str(RUTA_LOGO))
    if reduccion > 1:
        img = img.subsample(reduccion)
    return img


def poner_logo(padre, reduccion, **opciones):
    # Label con el logo; guarda la imagen en el label para que no se borre
    img = cargar_logo(padre, reduccion)
    if img is None:
        return None
    lbl = tk.Label(padre, image=img, bd=0, **opciones)
    lbl.image = img
    return lbl


def limpiar(frame):
    for elemento in frame.winfo_children():
        elemento.destroy()
