import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import date
from app import datos
from app.estilos import C1, C2, C3, C4, BLANCO, GRIS, VERDE, ROJO, aplicar_paleta


def open_win_canvas(parent: tk.Tk, pestana=0):
    win = tk.Toplevel(parent)
    win.title("Pizarra y progreso")
    win.geometry("920x600")
    win.minsize(800, 520)
    aplicar_paleta(win)

    tabs = ttk.Notebook(win)
    tabs.pack(fill="both", expand=True, padx=12, pady=(12, 0))

    tab_pizarra(tabs)
    tab_cubiculos(tabs)
    dibujar_progreso = tab_progreso(tabs)
    tabs.select(pestana)
    tabs.bind("<<NotebookTabChanged>>", lambda e: dibujar_progreso())

    ttk.Button(win, text="Cerrar", style="Sec.TButton", command=win.destroy)\
        .pack(pady=10, padx=12, anchor="e")
    return win


# ---------------- Pizarra ----------------
def tab_pizarra(tabs):
    frm = ttk.Frame(tabs, padding=10)
    tabs.add(frm, text="Pizarra")

    barra = ttk.Frame(frm)
    barra.pack(fill="x", pady=(0, 8))
    lienzo = tk.Canvas(frm, bg=BLANCO, highlightthickness=1, highlightbackground=C4,
                       cursor="crosshair")
    lienzo.pack(fill="both", expand=True)

    herramienta = tk.StringVar(value="lapiz")
    for texto, valor in (("Lápiz", "lapiz"), ("Línea", "linea"), ("Rectángulo", "rect"),
                         ("Óvalo", "ovalo"), ("Texto", "texto"), ("Borrador", "borrador")):
        ttk.Radiobutton(barra, text=texto, value=valor, variable=herramienta)\
            .pack(side="left", padx=(0, 8))

    ttk.Separator(barra, orient="vertical").pack(side="left", fill="y", padx=6)
    color = {"actual": C1}
    muestras = []

    def elegir_color(c):
        color["actual"] = c
        for m, mc in muestras:
            m.config(highlightbackground=C1 if mc == c else BLANCO)

    for c in (C1, C3, ROJO, VERDE, "#E0A800"):
        m = tk.Frame(barra, bg=c, width=20, height=20, cursor="hand2",
                     highlightthickness=2, highlightbackground=BLANCO)
        m.pack(side="left", padx=2)
        m.bind("<Button-1>", lambda e, c=c: elegir_color(c))
        muestras.append((m, c))
    elegir_color(C1)

    ttk.Label(barra, text="Grosor").pack(side="left", padx=(12, 4))
    grosor = tk.StringVar(value="3")
    ttk.Spinbox(barra, from_=1, to=20, width=4, textvariable=grosor, state="readonly")\
        .pack(side="left")

    abajo = ttk.Frame(frm)
    abajo.pack(fill="x", pady=(8, 0))
    cuadricula = tk.BooleanVar(value=False)

    pila = []                         # cada trazo es una lista de ids, para deshacer
    trazo = {"ids": [], "x": 0, "y": 0, "figura": None}

    def ancho():
        return int(grosor.get())

    def borrar_en(x, y):
        r = ancho() + 4
        for item in lienzo.find_overlapping(x - r, y - r, x + r, y + r):
            if "cuadricula" not in lienzo.gettags(item):
                lienzo.delete(item)

    def presionar(e):
        trazo["x"], trazo["y"] = e.x, e.y
        trazo["ids"] = []
        h = herramienta.get()
        if h == "texto":
            texto = simpledialog.askstring("Texto", "¿Qué quieres escribir?", parent=frm)
            if texto:
                i = lienzo.create_text(e.x, e.y, text=texto, fill=color["actual"], anchor="nw",
                                       font=("Segoe UI", 8 + ancho() * 2))
                pila.append([i])
        elif h == "borrador":
            borrar_en(e.x, e.y)
        elif h in ("linea", "rect", "ovalo"):
            if h == "linea":
                i = lienzo.create_line(e.x, e.y, e.x, e.y, fill=color["actual"], width=ancho(),
                                       capstyle="round")
            elif h == "rect":
                i = lienzo.create_rectangle(e.x, e.y, e.x, e.y, outline=color["actual"],
                                            width=ancho())
            else:
                i = lienzo.create_oval(e.x, e.y, e.x, e.y, outline=color["actual"],
                                       width=ancho())
            trazo["figura"] = i
            trazo["ids"].append(i)

    def arrastrar(e):
        h = herramienta.get()
        if h == "lapiz":
            i = lienzo.create_line(trazo["x"], trazo["y"], e.x, e.y, fill=color["actual"],
                                   width=ancho(), capstyle="round", smooth=True)
            trazo["ids"].append(i)
            trazo["x"], trazo["y"] = e.x, e.y
        elif h == "borrador":
            borrar_en(e.x, e.y)
        elif trazo["figura"] is not None:
            lienzo.coords(trazo["figura"], trazo["x"], trazo["y"], e.x, e.y)

    def soltar(e):
        if len(trazo["ids"]) > 0:
            pila.append(trazo["ids"])
        trazo["ids"] = []
        trazo["figura"] = None

    def deshacer(e=None):
        if len(pila) > 0:
            for i in pila.pop():
                lienzo.delete(i)

    def limpiar_pizarra():
        if len(pila) == 0:
            return
        if messagebox.askyesno("Limpiar", "¿Borrar toda la pizarra?", parent=frm):
            for trazo_viejo in pila:
                for i in trazo_viejo:
                    lienzo.delete(i)
            pila.clear()

    def pintar_cuadricula(e=None):
        lienzo.delete("cuadricula")
        if cuadricula.get():
            w, h = lienzo.winfo_width(), lienzo.winfo_height()
            for x in range(0, w, 25):
                lienzo.create_line(x, 0, x, h, fill=GRIS, tags="cuadricula")
            for y in range(0, h, 25):
                lienzo.create_line(0, y, w, y, fill=GRIS, tags="cuadricula")
            lienzo.tag_lower("cuadricula")

    ttk.Button(abajo, text="Deshacer", style="Sec.TButton", command=deshacer).pack(side="left")
    ttk.Button(abajo, text="Limpiar", style="Sec.TButton", command=limpiar_pizarra)\
        .pack(side="left", padx=8)
    ttk.Checkbutton(abajo, text="Cuadrícula", variable=cuadricula, command=pintar_cuadricula)\
        .pack(side="left", padx=8)
    ttk.Label(abajo, text="Ctrl+Z deshace", style="Chico.TLabel").pack(side="right")

    lienzo.bind("<ButtonPress-1>", presionar)
    lienzo.bind("<B1-Motion>", arrastrar)
    lienzo.bind("<ButtonRelease-1>", soltar)
    lienzo.bind("<Configure>", pintar_cuadricula)
    frm.winfo_toplevel().bind("<Control-z>", deshacer)


# ---------------- Mapa de cubiculos ----------------
def tab_cubiculos(tabs):
    frm = ttk.Frame(tabs, padding=10)
    tabs.add(frm, text="Mapa de cubículos")

    arriba = ttk.Frame(frm)
    arriba.pack(fill="x", pady=(0, 8))
    ttk.Label(arriba, text="Bloque:").pack(side="left")
    cmb_bloque = ttk.Combobox(arriba, state="readonly", width=10,
                              values=[b + " h" for b in datos.BLOQUES])
    cmb_bloque.current(0)
    cmb_bloque.pack(side="left", padx=6)
    lbl_libres = ttk.Label(arriba, style="Sub.TLabel")
    lbl_libres.pack(side="left", padx=16)

    # leyenda
    for texto, c in (("Ocupado", ROJO), ("Libre", VERDE)):
        ttk.Label(arriba, text=texto).pack(side="right", padx=(4, 10))
        tk.Frame(arriba, bg=c, width=16, height=16).pack(side="right")

    lienzo = tk.Canvas(frm, bg=BLANCO, highlightthickness=0)
    lienzo.pack(fill="both", expand=True)
    ttk.Label(frm, text="Haz clic en un cubículo verde para apartarlo.", style="Chico.TLabel")\
        .pack(anchor="w", pady=(6, 0))

    def bloque():
        return datos.BLOQUES[cmb_bloque.current()]

    def apartar(nombre):
        cub = datos.cubiculos[nombre]
        if bloque() in cub["ocupado"]:
            messagebox.showinfo("Ocupado", f"{nombre} ya está ocupado de {bloque()} h.",
                                parent=frm)
            return
        if messagebox.askyesno("Apartar", f"¿Apartar {nombre} ({cub['zona']}) "
                                          f"de {bloque()} h?", parent=frm):
            cub["ocupado"].append(bloque())
            dibujar()

    def dibujar(e=None):
        lienzo.delete("all")
        zonas = []
        for nombre, cub in datos.cubiculos.items():
            if cub["zona"] not in zonas:
                zonas.append(cub["zona"])

        libres = 0
        y = 20
        for zona in zonas:
            lienzo.create_text(20, y, text=zona, anchor="nw", fill=C2,
                               font=("Segoe UI", 12, "bold"))
            x = 20
            y += 28
            for nombre, cub in datos.cubiculos.items():
                if cub["zona"] != zona:
                    continue
                ocupado = bloque() in cub["ocupado"]
                if not ocupado:
                    libres += 1
                etiqueta = "cub_" + nombre.replace(" ", "_")
                lienzo.create_rectangle(x, y, x + 120, y + 70, fill=ROJO if ocupado else VERDE,
                                        outline="", tags=etiqueta)
                lienzo.create_text(x + 60, y + 28, text=nombre, fill=BLANCO,
                                   font=("Segoe UI", 12, "bold"), tags=etiqueta)
                lienzo.create_text(x + 60, y + 50, text="Ocupado" if ocupado else "Libre",
                                   fill=BLANCO, font=("Segoe UI", 9), tags=etiqueta)
                lienzo.tag_bind(etiqueta, "<Button-1>", lambda ev, n=nombre: apartar(n))
                lienzo.tag_bind(etiqueta, "<Enter>",
                                lambda ev: lienzo.config(cursor="hand2"))
                lienzo.tag_bind(etiqueta, "<Leave>", lambda ev: lienzo.config(cursor=""))
                x += 140
            y += 100
        lbl_libres.config(text=f"{libres} de {len(datos.cubiculos)} libres")

    cmb_bloque.bind("<<ComboboxSelected>>", dibujar)
    dibujar()


# ---------------- Progreso ----------------
def tab_progreso(tabs):
    frm = ttk.Frame(tabs, padding=10)
    tabs.add(frm, text="Mi progreso")
    lienzo = tk.Canvas(frm, bg=BLANCO, highlightthickness=0)
    lienzo.pack(fill="both", expand=True)

    def dibujar(e=None):
        if not lienzo.winfo_exists():
            return
        lienzo.delete("all")
        w = max(lienzo.winfo_width(), 600)
        h = max(lienzo.winfo_height(), 380)
        hoy = date.today()

        # horas por semana (0 = esta semana ... 5 = hace 5 semanas)
        semanas = [0, 0, 0, 0, 0, 0]
        sesiones = 0
        total = 0
        suma = 0
        calificadas = 0
        for r in datos.historial:
            if not datos.es_mio(r) or r["asistencia"] != "Sí":
                continue
            sesiones += 1
            total += r["horas"]
            if r["calificacion"] is not None:
                suma += r["calificacion"]
                calificadas += 1
            n = (hoy - r["fecha"]).days // 7
            if 0 <= n < 6:
                semanas[n] += r["horas"]

        # ---- tarjetas de resumen ----
        promedio = f"{suma / calificadas:.1f}" if calificadas else "-"
        resumen = [("Horas totales", f"{total:g}"), ("Sesiones", str(sesiones)),
                   ("Calificación promedio", promedio)]
        ancho_t = (w - 40 - 20 * 2) / 3
        for i, (titulo, valor) in enumerate(resumen):
            x = 20 + i * (ancho_t + 20)
            lienzo.create_rectangle(x, 16, x + ancho_t, 86, fill=GRIS, outline="")
            lienzo.create_text(x + 14, 26, text=titulo, anchor="nw", fill=C3,
                               font=("Segoe UI", 10))
            lienzo.create_text(x + 14, 46, text=valor, anchor="nw", fill=C1,
                               font=("Segoe UI", 20, "bold"))

        # ---- barras por semana ----
        lienzo.create_text(20, 106, text="Horas de asesoría por semana", anchor="nw", fill=C2,
                           font=("Segoe UI", 12, "bold"))
        base = h - 110
        arriba = 150
        maximo = max(max(semanas), 1)
        lienzo.create_line(40, base, w - 20, base, fill=C4)
        espacio = (w - 80) / 6
        for i in range(6):
            n = 5 - i                                   # de la mas vieja a la actual
            x = 50 + i * espacio
            alto = (base - arriba) * semanas[n] / maximo
            lienzo.create_rectangle(x + espacio * 0.2, base - alto, x + espacio * 0.8, base,
                                    fill=C3 if n == 0 else C4, outline="")
            if semanas[n] > 0:
                lienzo.create_text(x + espacio / 2, base - alto - 10, text=f"{semanas[n]:g} h",
                                   fill=C1, font=("Segoe UI", 9, "bold"))
            texto = "Esta semana" if n == 0 else f"Hace {n} sem"
            lienzo.create_text(x + espacio / 2, base + 12, text=texto, fill=C3,
                               font=("Segoe UI", 9))

        # ---- avance de temas ----
        dominados = datos.temas_dominados
        todos = dominados + len(datos.temas)
        avance = dominados / todos if todos else 0
        y = h - 60
        lienzo.create_text(20, y - 22, anchor="nw", fill=C2, font=("Segoe UI", 11, "bold"),
                           text=f"Temas dominados: {dominados} de {todos} ({avance:.0%})")
        lienzo.create_rectangle(20, y, w - 20, y + 20, fill=GRIS, outline="")
        if avance > 0:
            lienzo.create_rectangle(20, y, 20 + (w - 40) * avance, y + 20, fill=VERDE,
                                    outline="")

    lienzo.bind("<Configure>", dibujar)
    return dibujar
