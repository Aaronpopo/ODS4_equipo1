# Prototipo: calificar sesion (version nueva: open_form_calificar en src/app/win_form.py)
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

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

    st.configure("TButton", background=C3, foreground=BLANCO, padding=12,
                 font=("Segoe UI", 11, "bold"),
                 bordercolor=C3, lightcolor=C3, darkcolor=C3)
    st.map("TButton", background=[("active", C2)], bordercolor=[("active", C2)],
           lightcolor=[("active", C2)], darkcolor=[("active", C2)])


def open_win_form(parent: tk.Tk, tutor="Nombre tutor"):
    win = tk.Toplevel(parent)
    win.title("Califica la sesión")
    win.resizable(False, False)
    aplicar_paleta(win)

    card = ttk.Frame(win, padding=(34, 30))
    card.pack(expand=True, padx=24, pady=24)
    card.columnconfigure(0, weight=1)

    ttk.Label(card, text="Califica la sesión", style="Titulo.TLabel")\
        .grid(row=0, column=0, pady=(0, 16))

    foto = tk.Canvas(card, width=100, height=100, bg=BLANCO, highlightthickness=0)
    foto.create_oval(4, 4, 96, 96, fill=C4, outline=C3, width=2)
    foto.create_text(50, 50, text="Foto", fill=C1, font=("Segoe UI", 13, "bold"))
    foto.grid(row=1, column=0)

    ttk.Label(card, text=tutor, font=("Segoe UI", 13, "bold"))\
        .grid(row=2, column=0, pady=(8, 4))

    calificacion = tk.IntVar(value=0)
    marco = ttk.Frame(card)
    marco.grid(row=3, column=0)
    estrellas = []

    def pintar(n):
        for i, estrella in enumerate(estrellas):
            if i < n:
                estrella.config(text="★", foreground=C3)
            else:
                estrella.config(text="☆", foreground=C4)

    def elegir(n):
        calificacion.set(n)
        pintar(n)

    for i in range(5):
        e = ttk.Label(marco, text="☆", font=("Segoe UI", 34),
                      foreground=C4, cursor="hand2")
        e.pack(side="left", padx=2)
        e.bind("<Enter>", lambda ev, n=i + 1: pintar(n))
        e.bind("<Button-1>", lambda ev, n=i + 1: elegir(n))
        estrellas.append(e)
    marco.bind("<Leave>", lambda ev: pintar(calificacion.get()))

    ttk.Label(card, text="Retroalimentación", font=("Segoe UI", 11, "bold"))\
        .grid(row=4, column=0, sticky="w", pady=(16, 4))
    txt_retro = tk.Text(card, width=36, height=5, wrap="word", bg=BLANCO, fg=C4,
                        insertbackground=C1, relief="flat", font=("Segoe UI", 11),
                        highlightthickness=1, highlightbackground=C4,
                        highlightcolor=C3, padx=8, pady=8)
    txt_retro.grid(row=5, column=0, sticky="ew")
    txt_retro.insert("1.0", "(opcional)")
    vacio = {"placeholder": True}

    def al_entrar(ev):
        if vacio["placeholder"]:
            txt_retro.delete("1.0", "end")
            txt_retro.config(fg=C1)
            vacio["placeholder"] = False

    def al_salir(ev):
        if not txt_retro.get("1.0", "end").strip():
            txt_retro.delete("1.0", "end")
            txt_retro.insert("1.0", "(opcional)")
            txt_retro.config(fg=C4)
            vacio["placeholder"] = True

    txt_retro.bind("<FocusIn>", al_entrar)
    txt_retro.bind("<FocusOut>", al_salir)

    def validar_y_guardar():
        if calificacion.get() == 0:
            messagebox.showerror("Error", "Selecciona de 1 a 5 estrellas.")
            return
        retro = "" if vacio["placeholder"] else txt_retro.get("1.0", "end").strip()

        messagebox.showinfo(":3", "Datos guardados.")

    ttk.Button(card, text="Guardar", command=validar_y_guardar)\
        .grid(row=6, column=0, sticky="ew", pady=(20, 0))

    cerrar = ttk.Label(card, text="cerrar", style="Link.TLabel", cursor="hand2")
    cerrar.grid(row=7, column=0, pady=(14, 0))
    cerrar.bind("<Button-1>", lambda e: win.destroy())

    return win


if __name__ == "__main__":
    raiz = tk.Tk()
    raiz.withdraw()
    ventana = open_win_form(raiz)
    raiz.wait_window(ventana)
    raiz.destroy()
