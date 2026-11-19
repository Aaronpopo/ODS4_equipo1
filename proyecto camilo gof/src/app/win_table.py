import csv
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import date, timedelta
from app import datos
from app.estilos import C3, aplicar_paleta
from app.win_form import open_form_calificar


def open_win_table(parent: tk.Tk, pestana=0):
    win = tk.Toplevel(parent)
    win.title("Directorio e historial")
    win.geometry("940x540")
    win.minsize(820, 480)
    aplicar_paleta(win)

    tabs = ttk.Notebook(win)
    tabs.pack(fill="both", expand=True, padx=12, pady=(12, 0))

    tab_directorio(tabs)
    tab_historial(tabs)
    tabs.select(pestana)

    ttk.Button(win, text="Cerrar", style="Sec.TButton", command=win.destroy)\
        .pack(pady=10, padx=12, anchor="e")
    return win


def crear_tabla(padre, columnas, anchos):
    # Treeview con barra de scroll, columnas = [(clave, titulo)]
    marco = ttk.Frame(padre)
    tv = ttk.Treeview(marco, columns=[c for c, t in columnas], show="headings", height=12)
    for (clave, titulo), ancho in zip(columnas, anchos):
        tv.heading(clave, text=titulo)
        tv.column(clave, width=ancho, anchor="w" if ancho > 90 else "center")
    barra = ttk.Scrollbar(marco, orient="vertical", command=tv.yview)
    tv.configure(yscrollcommand=barra.set)
    tv.pack(side="left", fill="both", expand=True)
    barra.pack(side="right", fill="y")
    return marco, tv


# ---------------- Algoritmos de la materia ----------------
def busqueda_lineal(lista, texto, materia, tipo):
    # recorre uno por uno y se queda con los que cumplen
    encontrados = []
    texto = texto.lower()
    for t in lista:
        coincide = texto in t["nombre"].lower() or texto in t["materia"].lower()
        if coincide and materia in ("Todas", t["materia"]) and tipo in ("Todos", t["tipo"]):
            encontrados.append(t)
    return encontrados


def burbuja(lista, clave, descendente=False):
    # ordenamiento burbuja: compara vecinos y los intercambia
    lista = lista[:]
    n = len(lista)
    for i in range(n - 1):
        hubo_cambio = False
        for j in range(n - 1 - i):
            a = lista[j][clave]
            b = lista[j + 1][clave]
            if isinstance(a, str):
                a, b = a.lower(), b.lower()
            if (a < b) if descendente else (a > b):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                hubo_cambio = True
        if not hubo_cambio:
            break
    return lista


def fechas_del_tutor(horario):
    # "Lun 9-11, Mié 9-11" -> fechas de los proximos 14 dias que caen en esos dias
    bloques = []
    for parte in horario.split(","):
        pedazos = parte.strip().split()
        if len(pedazos) == 2 and pedazos[0] in datos.DIAS and pedazos[1] in datos.BLOQUES:
            bloques.append((datos.DIAS.index(pedazos[0]), pedazos[1]))
    opciones = []
    for n in range(1, 15):
        f = date.today() + timedelta(days=n)
        for dia_semana, hora in bloques:
            if f.weekday() == dia_semana:
                opciones.append((f, hora))
    return opciones


# ---------------- Directorio de tutores ----------------
def tab_directorio(tabs):
    frm = ttk.Frame(tabs, padding=12)
    tabs.add(frm, text="Directorio de tutores")
    frm.columnconfigure(0, weight=1)
    frm.rowconfigure(1, weight=1)
    es_alumno = datos.usuario["perfil"] == "Alumno"

    arriba = ttk.Frame(frm)
    arriba.grid(row=0, column=0, sticky="ew", pady=(0, 8))
    ttk.Label(arriba, text="Buscar:").pack(side="left")
    buscar = tk.StringVar()
    ttk.Entry(arriba, textvariable=buscar, width=22).pack(side="left", padx=(6, 14))
    ttk.Label(arriba, text="Materia:").pack(side="left")
    cmb_materia = ttk.Combobox(arriba, state="readonly", width=22,
                               values=["Todas"] + datos.materias)
    cmb_materia.set("Todas")
    cmb_materia.pack(side="left", padx=(6, 14))
    ttk.Label(arriba, text="Tipo:").pack(side="left")
    cmb_tipo = ttk.Combobox(arriba, state="readonly", width=10,
                            values=["Todos", "Tutor par", "Profesor"])
    cmb_tipo.set("Todos")
    cmb_tipo.pack(side="left", padx=6)

    columnas = [("nombre", "Nombre"), ("tipo", "Tipo"), ("materia", "Materia"),
                ("horario", "Horario"), ("ubicacion", "Ubicación"),
                ("calificacion", "Calificación")]
    marco, tv = crear_tabla(frm, columnas, [140, 80, 150, 160, 150, 90])
    marco.grid(row=1, column=0, sticky="nsew")

    lbl_info = ttk.Label(frm, style="Chico.TLabel")
    lbl_info.grid(row=2, column=0, sticky="w", pady=(4, 0))

    visibles = []
    orden = {"clave": None, "desc": False}

    def mostrar():
        tv.delete(*tv.get_children())
        for t in visibles:
            calif = "Nuevo" if t["calificacion"] == 0 else t["calificacion"]
            tv.insert("", "end", values=(t["nombre"], t["tipo"], t["materia"], t["horario"],
                                         t["ubicacion"], calif))
        lbl_info.config(text=f"{len(visibles)} de {len(datos.tutores)} tutores · "
                             "clic en un encabezado para ordenar")

    def filtrar(*args):
        visibles[:] = busqueda_lineal(datos.tutores, buscar.get().strip(),
                                      cmb_materia.get(), cmb_tipo.get())
        if orden["clave"]:
            visibles[:] = burbuja(visibles, orden["clave"], orden["desc"])
        mostrar()

    def ordenar(clave):
        # segundo clic en la misma columna invierte el orden
        if orden["clave"] == clave:
            orden["desc"] = not orden["desc"]
        else:
            orden["clave"] = clave
            orden["desc"] = clave == "calificacion"
        for c, titulo in columnas:
            flecha = (" ▼" if orden["desc"] else " ▲") if c == clave else ""
            tv.heading(c, text=titulo + flecha)
        visibles[:] = burbuja(visibles, clave, orden["desc"])
        mostrar()

    for c, t in columnas:
        tv.heading(c, command=lambda c=c: ordenar(c))

    def seleccionado():
        sel = tv.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecciona un tutor de la tabla.", parent=frm)
            return None
        return visibles[tv.index(sel[0])]

    def copiar_enlace():
        t = seleccionado()
        if t is None:
            return
        if t["enlace"] == "":
            messagebox.showinfo("Sin enlace", f"{t['nombre']} no tiene sala virtual.\n"
                                              f"Atiende en: {t['ubicacion']}", parent=frm)
            return
        frm.clipboard_clear()
        frm.clipboard_append(t["enlace"])
        messagebox.showinfo("Copiado", f"Enlace copiado:\n{t['enlace']}", parent=frm)

    def reservar():
        t = seleccionado()
        if t is None:
            return
        opciones = fechas_del_tutor(t["horario"])
        if len(opciones) == 0:
            messagebox.showinfo("Sin horario", f"{t['nombre']} todavía no tiene horario.",
                                parent=frm)
            return
        dialogo_reserva(frm, t, opciones)

    abajo = ttk.Frame(frm)
    abajo.grid(row=3, column=0, sticky="e", pady=(8, 0))
    ttk.Button(abajo, text="Copiar enlace", style="Sec.TButton", command=copiar_enlace)\
        .pack(side="left", padx=4)
    if es_alumno:
        ttk.Button(abajo, text="Reservar asesoría", command=reservar).pack(side="left", padx=4)
        tv.bind("<Double-1>", lambda e: reservar())

    buscar.trace_add("write", filtrar)
    cmb_materia.bind("<<ComboboxSelected>>", filtrar)
    cmb_tipo.bind("<<ComboboxSelected>>", filtrar)
    filtrar()


def dialogo_reserva(padre, tutor, opciones):
    nombre = datos.usuario["nombre"]
    win = tk.Toplevel(padre)
    win.title("Reservar asesoría")
    win.geometry("400x380")
    win.resizable(False, False)
    aplicar_paleta(win)
    win.transient(padre.winfo_toplevel())
    win.grab_set()

    frm = ttk.Frame(win, padding=20)
    frm.pack(fill="both", expand=True)
    ttk.Label(frm, text=f"{tutor['nombre']}", style="Titulo.TLabel").pack(anchor="w")
    ttk.Label(frm, text=f"{tutor['materia']} · {tutor['ubicacion']}", style="Sub.TLabel")\
        .pack(anchor="w", pady=(0, 10))

    ttk.Label(frm, text="Fecha y hora").pack(anchor="w")
    textos = [f"{datos.DIAS[f.weekday()]} {f:%d/%m} · {h} h" for f, h in opciones]
    cmb_fecha = ttk.Combobox(frm, state="readonly", values=textos)
    cmb_fecha.current(0)
    cmb_fecha.pack(fill="x", pady=(2, 8))

    ttk.Label(frm, text="Tema").pack(anchor="w")
    ent_tema = ttk.Entry(frm)
    ent_tema.pack(fill="x", pady=(2, 8))

    ttk.Label(frm, text="Modalidad").pack(anchor="w")
    cmb_modalidad = ttk.Combobox(frm, state="readonly", values=["Presencial", "En línea"])
    cmb_modalidad.set("En línea" if tutor["ubicacion"] == "Sala virtual" else "Presencial")
    cmb_modalidad.pack(fill="x", pady=(2, 8))

    def enviar():
        tema = ent_tema.get().strip()
        if tema == "":
            messagebox.showerror("Error", "Escribe el tema que quieres ver.", parent=win)
            return
        if cmb_modalidad.get() == "En línea" and tutor["enlace"] == "":
            messagebox.showerror("Error", "Este tutor no tiene sala virtual, elige Presencial.",
                                 parent=win)
            return
        fecha, hora = opciones[cmb_fecha.current()]
        # revisar traslape con la agenda y con lo que ya pidio
        for a in datos.agenda:
            if a["alumno"] == nombre and a["fecha"] == fecha and a["hora"] == hora:
                messagebox.showerror("Traslape", f"Ya tienes asesoría de {a['materia']} "
                                                 "en ese horario.", parent=win)
                return
        for s in datos.solicitudes:
            if s["alumno"] == nombre and s["estado"] == "Pendiente" \
                    and s["fecha"] == fecha and s["hora"] == hora:
                messagebox.showerror("Traslape", "Ya enviaste una solicitud para ese horario.",
                                     parent=win)
                return
        datos.solicitudes.append({"alumno": nombre, "tutor": tutor["nombre"],
                                  "materia": tutor["materia"], "tema": tema, "fecha": fecha,
                                  "hora": hora, "modalidad": cmb_modalidad.get(),
                                  "estado": "Pendiente"})
        messagebox.showinfo("Enviada", f"Solicitud enviada a {tutor['nombre']}.\n"
                                       "Puedes verla en Grupos y listas > Solicitudes.",
                            parent=win)
        win.destroy()

    ttk.Button(frm, text="Enviar solicitud", command=enviar).pack(fill="x", pady=(10, 4))
    ttk.Button(frm, text="Cancelar", style="Sec.TButton", command=win.destroy).pack(fill="x")
    ent_tema.focus_set()


# ---------------- Historial ----------------
def tab_historial(tabs):
    frm = ttk.Frame(tabs, padding=12)
    tabs.add(frm, text="Historial")
    frm.columnconfigure(0, weight=1)
    frm.rowconfigure(1, weight=1)
    es_alumno = datos.usuario["perfil"] == "Alumno"

    ttk.Label(frm, text="Tus asesorías pasadas", style="Sub.TLabel")\
        .grid(row=0, column=0, sticky="w", pady=(0, 6))

    con_quien = "Tutor" if es_alumno else "Alumno"
    columnas = [("fecha", "Fecha"), ("con", con_quien), ("materia", "Materia"), ("tema", "Tema"),
                ("asistencia", "Asistencia"), ("horas", "Horas"), ("calificacion", "Calificación")]
    marco, tv = crear_tabla(frm, columnas, [80, 140, 140, 160, 80, 60, 90])
    marco.grid(row=1, column=0, sticky="nsew")

    lbl_notas = ttk.Label(frm, text="Selecciona una sesión para ver las notas.",
                          style="Sub.TLabel", wraplength=780, justify="left")
    lbl_notas.grid(row=2, column=0, sticky="w", pady=(8, 0))
    lbl_totales = ttk.Label(frm, style="Chico.TLabel")
    lbl_totales.grid(row=3, column=0, sticky="w", pady=(2, 0))

    mias = []

    def refrescar():
        if not tv.winfo_exists():
            return
        mias[:] = [h for h in datos.historial if datos.es_mio(h)]
        mias.sort(key=lambda h: h["fecha"], reverse=True)
        tv.delete(*tv.get_children())
        horas = 0
        for h in mias:
            otro = h["tutor"] if es_alumno else h["alumno"]
            calif = "-" if h["calificacion"] is None else h["calificacion"]
            tv.insert("", "end", values=(f"{h['fecha']:%d/%m/%Y}", otro, h["materia"], h["tema"],
                                         h["asistencia"], h["horas"], calif))
            horas += h["horas"]
        lbl_totales.config(text=f"{len(mias)} sesiones · {horas} horas en total")

    def ver_notas(e=None):
        sel = tv.selection()
        if sel:
            h = mias[tv.index(sel[0])]
            lbl_notas.config(text=f"Notas: {h['notas']}", foreground=C3)

    def exportar():
        if len(mias) == 0:
            messagebox.showinfo("Exportar", "No hay sesiones para exportar.", parent=frm)
            return
        ruta = filedialog.asksaveasfilename(parent=frm, defaultextension=".csv",
                                            initialfile="historial_studylink.csv",
                                            filetypes=[("CSV", "*.csv")])
        if not ruta:
            return
        horas = 0
        suma = 0
        calificadas = 0
        with open(ruta, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["Fecha", con_quien, "Materia", "Tema", "Asistencia", "Horas",
                        "Calificación", "Notas"])
            for h in mias:
                otro = h["tutor"] if es_alumno else h["alumno"]
                calif = "" if h["calificacion"] is None else h["calificacion"]
                w.writerow([f"{h['fecha']:%d/%m/%Y}", otro, h["materia"], h["tema"],
                            h["asistencia"], h["horas"], calif, h["notas"]])
                horas += h["horas"]
                if h["calificacion"] is not None:
                    suma += h["calificacion"]
                    calificadas += 1
            promedio = round(suma / calificadas, 1) if calificadas else ""
            w.writerow(["TOTAL", f"{len(mias)} sesiones", "", "", "", horas, promedio, ""])
        messagebox.showinfo("Exportar", "Resumen guardado.", parent=frm)

    def calificar():
        w = open_form_calificar(frm.winfo_toplevel())
        if w is not None:
            w.bind("<Destroy>", lambda e: refrescar() if e.widget == w else None)

    abajo = ttk.Frame(frm)
    abajo.grid(row=4, column=0, sticky="e", pady=(8, 0))
    ttk.Button(abajo, text="Exportar a CSV", style="Sec.TButton", command=exportar)\
        .pack(side="left", padx=4)
    if es_alumno:
        ttk.Button(abajo, text="Calificar sesión", command=calificar).pack(side="left", padx=4)

    tv.bind("<<TreeviewSelect>>", ver_notas)
    refrescar()
