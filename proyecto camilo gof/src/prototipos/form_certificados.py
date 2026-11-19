# Prototipo: adjuntar certificados (version nueva: open_form_certificados en src/app/win_form.py)
import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

C1, C2, C3, C4 = "#06162B", "#0B2A4A", "#1D4D7A", "#8FB3C7"
BLANCO = "#FFFFFF"


def aplicar_paleta(win):
    win.configure(bg=BLANCO)
    st = ttk.Style(win)
    st.theme_use("clam")
    st.configure(".", background=BLANCO, foreground=C1, font=("Segoe UI", 11))

    st.configure("Titulo.TLabel", font=("Segoe UI", 20, "bold"))
    st.configure("Sub.TLabel", foreground=C3)
    st.configure("Link.TLabel", foreground=C3, font=("Segoe UI", 10, "underline"))
    st.configure("TSeparator", background=C4)

    st.configure("TEntry", fieldbackground=BLANCO, foreground=C1, insertcolor=C1,
                 padding=8, bordercolor=C4, lightcolor=C4, darkcolor=C4)
    st.map("TEntry", bordercolor=[("focus", C3)],
           lightcolor=[("focus", C3)], darkcolor=[("focus", C3)])

    st.configure("TButton", background=C3, foreground=BLANCO, padding=12,
                 font=("Segoe UI", 11, "bold"),
                 bordercolor=C3, lightcolor=C3, darkcolor=C3)
    st.map("TButton", background=[("active", C2)], bordercolor=[("active", C2)],
           lightcolor=[("active", C2)], darkcolor=[("active", C2)])

    st.configure("Sec.TButton", background=BLANCO, foreground=C3, padding=8,
                 bordercolor=C3, lightcolor=BLANCO, darkcolor=BLANCO)
    st.map("Sec.TButton", background=[("active", C4)], foreground=[("active", C1)],
           bordercolor=[("active", C3)], lightcolor=[("active", C4)],
           darkcolor=[("active", C4)])

    st.configure("Vertical.TScrollbar", background=C4, troughcolor=BLANCO,
                 bordercolor=BLANCO, arrowcolor=C1, lightcolor=C4, darkcolor=C4)


def open_win_form(parent: tk.Tk):
    win = tk.Toplevel(parent)
    win.title("Adjuntado de certificados")
    win.geometry("560x720")
    win.minsize(460, 560)
    aplicar_paleta(win)

    tk.Label(win, text="StudyLink", bg=BLANCO, fg=C2,
             font=("Segoe UI", 18, "bold")).pack(pady=(14, 10))

    panel = ttk.Frame(win, padding=(28, 24))    # panel claro
    panel.pack(fill="both", expand=True, padx=28, pady=(0, 28))

    ttk.Label(panel, text="Adjuntado de certificados", style="Titulo.TLabel")\
        .pack(anchor="w")
    ttk.Separator(panel).pack(fill="x", pady=(8, 14))

    botones = ttk.Frame(panel)
    botones.pack(side="bottom", fill="x", pady=(16, 0))
    botones.columnconfigure(0, weight=1)
    botones.columnconfigure(1, weight=1)

    fila_agregar = ttk.Frame(panel)
    fila_agregar.pack(side="bottom", fill="x", pady=(6, 0))

    zona = ttk.Frame(panel)
    zona.pack(fill="both", expand=True)
    lienzo = tk.Canvas(zona, bg=BLANCO, highlightthickness=0)
    barra = ttk.Scrollbar(zona, orient="vertical", command=lienzo.yview)
    lista = ttk.Frame(lienzo)
    id_lista = lienzo.create_window((0, 0), window=lista, anchor="nw")
    lista.bind("<Configure>",
               lambda e: lienzo.configure(scrollregion=lienzo.bbox("all")))
    lienzo.bind("<Configure>", lambda e: lienzo.itemconfigure(id_lista, width=e.width))
    lienzo.configure(yscrollcommand=barra.set)
    lienzo.pack(side="left", fill="both", expand=True)
    barra.pack(side="right", fill="y")
    win.bind("<MouseWheel>",
             lambda e: lienzo.yview_scroll(-1 if e.delta > 0 else 1, "units"))

    filas = []

    def agregar_fila():
        n = len(filas) + 1
        marco = tk.Frame(lista, bg=BLANCO, highlightbackground=C4, highlightthickness=1)
        marco.pack(fill="x", pady=(0, 12), padx=(0, 8))
        interior = ttk.Frame(marco, padding=14)
        interior.pack(fill="x")

        ttk.Label(interior, text=f"Certificado {n}", style="Sub.TLabel",
                  font=("Segoe UI", 10, "bold")).pack(anchor="w")
        ttk.Label(interior, text="Nombre de certificación").pack(anchor="w", pady=(6, 0))
        ent_nombre = ttk.Entry(interior, font=("Segoe UI", 12))
        ent_nombre.pack(fill="x", pady=(4, 8))

        linea = ttk.Frame(interior)
        linea.pack(fill="x")
        archivo = {"ruta": ""}
        lbl_archivo = ttk.Label(linea, text="Ningún archivo", style="Sub.TLabel")

        def adjuntar():
            ruta = filedialog.askopenfilename(
                filetypes=[("Certificados", "*.pdf *.png *.jpg *.jpeg"),
                           ("Todos", "*.*")])
            if ruta:
                archivo["ruta"] = ruta
                lbl_archivo.config(text=os.path.basename(ruta)[:26])

        ttk.Button(linea, text="Adjuntar archivo", style="Sec.TButton",
                   command=adjuntar).pack(side="left")
        lbl_archivo.pack(side="left", padx=12)
        filas.append((ent_nombre, archivo))
        lienzo.update_idletasks()
        lienzo.yview_moveto(1.0)

    def validar_y_guardar():
        lineas = []
        for ent_nombre, archivo in filas:
            nombre = ent_nombre.get().strip()
            if not nombre:
                messagebox.showerror("Error", "El nombre de la certificación es requerido.")
                return
            if not archivo["ruta"]:
                messagebox.showerror("Error", f"Adjunta el archivo de «{nombre}».")
                return
            lineas.append(f"Certificado: {nombre}\nArchivo: {archivo['ruta']}\n")
        ruta = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Texto", "*.txt")])
        if ruta:
            with open(ruta, "w", encoding="utf-8") as f:
                f.write("\n".join(lineas))
            messagebox.showinfo("OK", "Datos guardados.")

    mas = tk.Canvas(fila_agregar, width=28, height=28, bg=BLANCO,
                    highlightthickness=0, cursor="hand2")
    mas.create_oval(2, 2, 26, 26, outline=C3, width=2)
    mas.create_text(14, 14, text="+", fill=C3, font=("Segoe UI", 14, "bold"))
    mas.pack(side="left")
    txt_mas = ttk.Label(fila_agregar, text="Agregar certificado", foreground=C3,
                        font=("Segoe UI", 12, "bold"), cursor="hand2")
    txt_mas.pack(side="left", padx=8)
    for pieza in (mas, txt_mas):
        pieza.bind("<Button-1>", lambda e: agregar_fila())

    ttk.Button(botones, text="Guardar", command=validar_y_guardar)\
        .grid(row=0, column=0, sticky="ew", padx=(0, 6))
    ttk.Button(botones, text="Cerrar", style="Sec.TButton", command=win.destroy)\
        .grid(row=0, column=1, sticky="ew", padx=(6, 0))

    agregar_fila()
    return win


if __name__ == "__main__":
    raiz = tk.Tk()
    raiz.withdraw()
    ventana = open_win_form(raiz)
    raiz.wait_window(ventana)
    raiz.destroy()
