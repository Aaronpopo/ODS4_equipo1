import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from app import datos
from app.estilos import C1, C2, C3, C4, BLANCO, aplicar_paleta, encabezado


def open_win_form(parent: tk.Tk):
    # menu de formularios, cambia segun el perfil
    win = tk.Toplevel(parent)
    win.title("Formularios")
    win.geometry("420x470")
    aplicar_paleta(win)
    panel = encabezado(win, "Formularios")

    perfil = datos.usuario["perfil"]
    if perfil == "Alumno":
        opciones = [("Calificar una sesión", open_form_calificar),
                    ("Quiero ser tutor par", open_form_tutor),
                    ("Adjuntar certificados", open_form_certificados)]
    elif perfil == "Tutor par":
        opciones = [("Mi disponibilidad", open_form_disponibilidad),
                    ("Asistencia y seguimiento", open_form_seguimiento),
                    ("Perfil de tutor / kardex", open_form_tutor),
                    ("Adjuntar certificados", open_form_certificados)]
    else:
        opciones = [("Perfil de profesor", open_form_profesor),
                    ("Mi disponibilidad", open_form_disponibilidad),
                    ("Asistencia y seguimiento", open_form_seguimiento)]

    ttk.Label(panel, text=f"Perfil: {perfil}", style="Sub.TLabel").pack(anchor="w", pady=(0, 8))
    for texto, funcion in opciones:
        ttk.Button(panel, text=texto, command=lambda f=funcion: f(win)).pack(fill="x", pady=5)
    ttk.Button(panel, text="Cerrar", style="Sec.TButton", command=win.destroy)\
        .pack(side="bottom", fill="x")
    return win


# ---------------- Crear cuenta ----------------
def open_form_registro(parent):
    win = tk.Toplevel(parent)
    win.title("Crear cuenta - StudyLink")
    win.geometry("460x720")
    aplicar_paleta(win)
    panel = encabezado(win, "Crear cuenta")

    campos = {}
    for etiqueta in ("Nombre", "Apellidos", "Correo", "Contraseña", "Edad",
                     "Institución educativa"):
        ttk.Label(panel, text=etiqueta).pack(anchor="w")
        ent = ttk.Entry(panel, show="*" if etiqueta == "Contraseña" else "")
        ent.pack(fill="x", pady=(2, 6))
        campos[etiqueta] = ent

    ttk.Label(panel, text="Nivel educativo").pack(anchor="w")
    nivel = ttk.Combobox(panel, state="readonly",
                         values=["Secundaria", "Preparatoria", "Universidad"])
    nivel.pack(fill="x", pady=(2, 6))

    def registrar():
        for etiqueta, ent in campos.items():
            if ent.get().strip() == "":
                messagebox.showerror("Error", f"Falta llenar: {etiqueta}", parent=win)
                return
        if nivel.get() == "":
            messagebox.showerror("Error", "Selecciona tu nivel educativo.", parent=win)
            return
        correo = campos["Correo"].get().strip().lower()
        edad = campos["Edad"].get().strip()
        if "@" not in correo:
            messagebox.showerror("Error", "El correo no es válido.", parent=win)
            return
        if not edad.isdigit() or int(edad) < 12 or int(edad) > 99:
            messagebox.showerror("Error", "La edad debe ser un número entre 12 y 99.", parent=win)
            return
        if len(campos["Contraseña"].get()) < 4:
            messagebox.showerror("Error", "La contraseña es muy corta.", parent=win)
            return
        for c in datos.cuentas:
            if c["correo"] == correo:
                messagebox.showerror("Error", "Ese correo ya está registrado.", parent=win)
                return

        nombre = campos["Nombre"].get().strip() + " " + campos["Apellidos"].get().strip()
        datos.cuentas.append({"nombre": nombre, "correo": correo,
                              "contra": campos["Contraseña"].get(), "perfil": "Alumno"})
        messagebox.showinfo("Registro", "Cuenta creada correctamente. Ya puedes iniciar sesión.",
                            parent=win)
        win.destroy()

    ttk.Button(panel, text="Crear cuenta", command=registrar).pack(fill="x", pady=(14, 0))
    return win


# ---------------- Registro de tutor par (kardex) ----------------
def open_form_tutor(parent):
    win = tk.Toplevel(parent)
    win.title("Registro de tutor par")
    win.geometry("480x700")
    aplicar_paleta(win)
    panel = encabezado(win, "Quiero ser tutor par")

    ttk.Label(panel, text="Para dar asesorías necesitas al menos 90 en la materia\n"
                          "y adjuntar tu kardex.", style="Sub.TLabel").pack(anchor="w", pady=(0, 10))

    ttk.Label(panel, text="Nombre").pack(anchor="w")
    ent_nombre = ttk.Entry(panel)
    ent_nombre.insert(0, datos.usuario["nombre"])
    ent_nombre.pack(fill="x", pady=(2, 6))

    ttk.Label(panel, text="Matrícula (ej. A01234567)").pack(anchor="w")
    ent_matricula = ttk.Entry(panel)
    ent_matricula.pack(fill="x", pady=(2, 6))

    ttk.Label(panel, text="Materia que quieres impartir").pack(anchor="w")
    cmb_materia = ttk.Combobox(panel, state="readonly", values=datos.materias)
    cmb_materia.pack(fill="x", pady=(2, 6))

    ttk.Label(panel, text="Calificación que sacaste en esa materia (0-100)").pack(anchor="w")
    ent_calif = ttk.Entry(panel, width=10)
    ent_calif.pack(anchor="w", pady=(2, 6))

    ttk.Label(panel, text="Lugar o sala virtual").pack(anchor="w")
    ent_lugar = ttk.Entry(panel)
    ent_lugar.pack(fill="x", pady=(2, 6))

    linea = ttk.Frame(panel)
    linea.pack(fill="x", pady=(6, 0))
    kardex = {"ruta": ""}
    lbl_kardex = ttk.Label(linea, text="Sin kardex", style="Sub.TLabel")

    def adjuntar():
        ruta = filedialog.askopenfilename(parent=win,
                                          filetypes=[("Kardex", "*.pdf *.png *.jpg"),
                                                     ("Todos", "*.*")])
        if ruta:
            kardex["ruta"] = ruta
            lbl_kardex.config(text=os.path.basename(ruta)[:28])

    ttk.Button(linea, text="Adjuntar kardex", style="Sec.TButton", command=adjuntar)\
        .pack(side="left")
    lbl_kardex.pack(side="left", padx=12)

    def validar_y_guardar():
        nombre = ent_nombre.get().strip()
        matricula = ent_matricula.get().strip().upper()
        calif = ent_calif.get().strip()
        if not nombre:
            messagebox.showerror("Error", "El nombre es requerido.", parent=win)
            return
        if len(matricula) != 9 or matricula[0] != "A" or not matricula[1:].isdigit():
            messagebox.showerror("Error", "La matrícula debe ser A seguida de 8 números.",
                                 parent=win)
            return
        if cmb_materia.get() == "":
            messagebox.showerror("Error", "Selecciona una materia.", parent=win)
            return
        if not calif.isdigit() or int(calif) > 100:
            messagebox.showerror("Error", "La calificación debe ser un número de 0 a 100.",
                                 parent=win)
            return
        if int(calif) < 90:
            messagebox.showwarning("Aviso", "Necesitas al menos 90 en la materia para ser tutor.",
                                   parent=win)
            return
        if not kardex["ruta"]:
            messagebox.showerror("Error", "Adjunta tu kardex.", parent=win)
            return

        lugar = ent_lugar.get().strip() or "Por definir"
        tutor = datos.buscar_tutor(nombre)
        if tutor is None:
            datos.tutores.append({"nombre": nombre, "tipo": "Tutor par",
                                  "materia": cmb_materia.get(), "horario": "Por definir",
                                  "ubicacion": lugar,
                                  "enlace": lugar if lugar.startswith("http") else "",
                                  "calificacion": 0})
        else:
            tutor["materia"] = cmb_materia.get()
            tutor["ubicacion"] = lugar
        messagebox.showinfo("OK", "Registro enviado. Ya apareces en el directorio de tutores.",
                            parent=win)
        win.destroy()

    botones = ttk.Frame(panel)
    botones.pack(side="bottom", fill="x")
    botones.columnconfigure(0, weight=1)
    botones.columnconfigure(1, weight=1)
    ttk.Button(botones, text="Guardar", command=validar_y_guardar)\
        .grid(row=0, column=0, sticky="ew", padx=(0, 6))
    ttk.Button(botones, text="Cerrar", style="Sec.TButton", command=win.destroy)\
        .grid(row=0, column=1, sticky="ew", padx=(6, 0))
    return win


# ---------------- Perfil del profesor ----------------
def open_form_profesor(parent):
    win = tk.Toplevel(parent)
    win.title("Perfil de profesor")
    win.geometry("460x560")
    aplicar_paleta(win)
    panel = encabezado(win, "Perfil de profesor")

    tutor = datos.buscar_tutor(datos.usuario["nombre"])

    ttk.Label(panel, text="Departamento").pack(anchor="w")
    cmb_depto = ttk.Combobox(panel, state="readonly", values=datos.departamentos)
    cmb_depto.pack(fill="x", pady=(2, 6))

    ttk.Label(panel, text="Materia").pack(anchor="w")
    cmb_materia = ttk.Combobox(panel, state="readonly", values=datos.materias)
    cmb_materia.pack(fill="x", pady=(2, 6))

    ttk.Label(panel, text="Cubículo").pack(anchor="w")
    ent_cub = ttk.Entry(panel)
    ent_cub.pack(fill="x", pady=(2, 6))

    ttk.Label(panel, text="Enlace de sala virtual").pack(anchor="w")
    ent_enlace = ttk.Entry(panel)
    ent_enlace.pack(fill="x", pady=(2, 6))

    if tutor is not None:
        cmb_materia.set(tutor["materia"])
        ent_cub.insert(0, tutor["ubicacion"])
        ent_enlace.insert(0, tutor["enlace"])

    def guardar():
        if cmb_depto.get() == "" or cmb_materia.get() == "":
            messagebox.showerror("Error", "Selecciona departamento y materia.", parent=win)
            return
        if ent_cub.get().strip() == "":
            messagebox.showerror("Error", "Escribe tu cubículo.", parent=win)
            return
        enlace = ent_enlace.get().strip()
        if enlace and not enlace.startswith("http"):
            messagebox.showerror("Error", "El enlace debe empezar con http.", parent=win)
            return

        t = datos.buscar_tutor(datos.usuario["nombre"])
        if t is None:
            t = {"nombre": datos.usuario["nombre"], "tipo": "Profesor", "horario": "Por definir",
                 "calificacion": 0}
            datos.tutores.append(t)
        t["materia"] = cmb_materia.get()
        t["ubicacion"] = "Cubículo " + ent_cub.get().strip() \
            if not ent_cub.get().lower().startswith("cub") else ent_cub.get().strip()
        t["enlace"] = enlace
        t["departamento"] = cmb_depto.get()
        messagebox.showinfo("OK", "Perfil guardado.", parent=win)
        win.destroy()

    ttk.Button(panel, text="Guardar", command=guardar).pack(fill="x", pady=(16, 6))
    ttk.Button(panel, text="Cerrar", style="Sec.TButton", command=win.destroy).pack(fill="x")
    return win


# ---------------- Disponibilidad ----------------
def open_form_disponibilidad(parent):
    win = tk.Toplevel(parent)
    win.title("Mi disponibilidad")
    win.geometry("560x560")
    aplicar_paleta(win)
    panel = encabezado(win, "Mi disponibilidad")

    nombre = datos.usuario["nombre"]
    guardado = datos.disponibilidad.get(nombre, {"bloques": [], "descanso": 10, "antelacion": 12})
    dias = datos.DIAS[:5]

    ttk.Label(panel, text="Marca tus bloques libres de la semana", style="Sub.TLabel")\
        .pack(anchor="w")
    tabla = ttk.Frame(panel)
    tabla.pack(pady=8)

    marcas = {}
    for c, d in enumerate(dias):
        ttk.Label(tabla, text=d, font=("Segoe UI", 10, "bold")).grid(row=0, column=c + 1, padx=6)
    for f, b in enumerate(datos.BLOQUES):
        ttk.Label(tabla, text=b + " h").grid(row=f + 1, column=0, sticky="e", padx=(0, 8))
        for c, d in enumerate(dias):
            v = tk.BooleanVar(value=(d + " " + b) in guardado["bloques"])
            ttk.Checkbutton(tabla, variable=v).grid(row=f + 1, column=c + 1, pady=2)
            marcas[d + " " + b] = v

    reglas = ttk.Frame(panel)
    reglas.pack(fill="x", pady=(10, 0))
    ttk.Label(reglas, text="Descanso entre citas (min)").grid(row=0, column=0, sticky="w")
    descanso = tk.StringVar(value=str(guardado["descanso"]))
    ttk.Spinbox(reglas, from_=0, to=30, increment=5, width=6, textvariable=descanso,
                state="readonly").grid(row=0, column=1, padx=10, pady=4)
    ttk.Label(reglas, text="Antelación mínima para reservar (horas)").grid(row=1, column=0,
                                                                          sticky="w")
    antelacion = tk.StringVar(value=str(guardado["antelacion"]))
    ttk.Spinbox(reglas, from_=1, to=48, width=6, textvariable=antelacion,
                state="readonly").grid(row=1, column=1, padx=10, pady=4)

    def guardar():
        elegidos = []
        for clave, v in marcas.items():
            if v.get():
                elegidos.append(clave)
        if len(elegidos) == 0:
            messagebox.showerror("Error", "Marca al menos un bloque.", parent=win)
            return

        # revisar que no deje fuera una asesoria que ya tiene agendada
        for a in datos.agenda:
            if a["tutor"] == nombre:
                clave = datos.DIAS[a["fecha"].weekday()] + " " + a["hora"]
                if clave not in elegidos:
                    if not messagebox.askyesno(
                            "Traslape",
                            f"Tienes una asesoría el {a['fecha']:%d/%m} de {a['hora']} h "
                            "y ese bloque no está marcado.\n¿Guardar de todos modos?", parent=win):
                        return
                    break

        datos.disponibilidad[nombre] = {"bloques": elegidos, "descanso": int(descanso.get()),
                                        "antelacion": int(antelacion.get())}
        tutor = datos.buscar_tutor(nombre)
        if tutor is not None:
            tutor["horario"] = ", ".join(elegidos)
        messagebox.showinfo("OK", f"Disponibilidad guardada ({len(elegidos)} bloques).",
                            parent=win)
        win.destroy()

    botones = ttk.Frame(panel)
    botones.pack(side="bottom", fill="x")
    botones.columnconfigure(0, weight=1)
    botones.columnconfigure(1, weight=1)
    ttk.Button(botones, text="Guardar", command=guardar)\
        .grid(row=0, column=0, sticky="ew", padx=(0, 6))
    ttk.Button(botones, text="Cerrar", style="Sec.TButton", command=win.destroy)\
        .grid(row=0, column=1, sticky="ew", padx=(6, 0))
    return win


# ---------------- Asistencia y seguimiento (tutor) ----------------
def open_form_seguimiento(parent):
    nombre = datos.usuario["nombre"]
    mias = [a for a in datos.agenda if a["tutor"] == nombre]
    if len(mias) == 0:
        messagebox.showinfo("Seguimiento", "No tienes asesorías agendadas.\n"
                                           "Acepta solicitudes en Grupos y listas > Solicitudes.")
        return None

    win = tk.Toplevel(parent)
    win.title("Asistencia y seguimiento")
    win.geometry("480x580")
    aplicar_paleta(win)
    panel = encabezado(win, "Asistencia y seguimiento")

    ttk.Label(panel, text="Asesoría").pack(anchor="w")
    textos = [f"{a['fecha']:%d/%m} {a['hora']} h - {a['alumno']} ({a['materia']})" for a in mias]
    cmb = ttk.Combobox(panel, state="readonly", values=textos)
    cmb.pack(fill="x", pady=(2, 8))
    cmb.current(0)

    ttk.Label(panel, text="¿El alumno asistió?").pack(anchor="w")
    asistio = tk.StringVar(value="Sí")
    fila = ttk.Frame(panel)
    fila.pack(anchor="w", pady=(2, 8))
    ttk.Radiobutton(fila, text="Sí", value="Sí", variable=asistio).pack(side="left")
    ttk.Radiobutton(fila, text="No", value="No", variable=asistio).pack(side="left", padx=12)

    ttk.Label(panel, text="Duración (horas)").pack(anchor="w")
    horas = tk.StringVar(value="1.0")
    ttk.Spinbox(panel, from_=0.5, to=3, increment=0.5, width=6, textvariable=horas,
                state="readonly").pack(anchor="w", pady=(2, 8))

    ttk.Label(panel, text="Temas que necesita reforzar").pack(anchor="w")
    txt_notas = tk.Text(panel, height=5, wrap="word", bg=BLANCO, fg=C1, relief="flat",
                        font=("Segoe UI", 11), highlightthickness=1, highlightbackground=C4,
                        highlightcolor=C3, padx=8, pady=8)
    txt_notas.pack(fill="x")

    def guardar():
        a = mias[cmb.current()]
        notas = txt_notas.get("1.0", "end").strip()
        if asistio.get() == "Sí" and notas == "":
            messagebox.showerror("Error", "Escribe al menos una nota de seguimiento.", parent=win)
            return
        datos.historial.append({"fecha": a["fecha"], "alumno": a["alumno"], "tutor": a["tutor"],
                                "materia": a["materia"], "tema": a["tema"],
                                "asistencia": asistio.get(),
                                "horas": float(horas.get()) if asistio.get() == "Sí" else 0,
                                "calificacion": None,
                                "notas": notas if notas else "No se presentó."})
        datos.agenda.remove(a)
        messagebox.showinfo("OK", "Asistencia registrada.", parent=win)
        win.destroy()

    ttk.Button(panel, text="Guardar", command=guardar).pack(fill="x", pady=(16, 6))
    ttk.Button(panel, text="Cerrar", style="Sec.TButton", command=win.destroy).pack(fill="x")
    return win


# ---------------- Adjuntar certificados (Saúl) ----------------
def open_form_certificados(parent: tk.Tk):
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
                parent=win,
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
        nuevos = []
        for ent_nombre, archivo in filas:
            nombre = ent_nombre.get().strip()
            if not nombre:
                messagebox.showerror("Error", "El nombre de la certificación es requerido.",
                                     parent=win)
                return
            if not archivo["ruta"]:
                messagebox.showerror("Error", f"Adjunta el archivo de «{nombre}».", parent=win)
                return
            nuevos.append({"usuario": datos.usuario["nombre"], "nombre": nombre,
                           "archivo": archivo["ruta"]})
        datos.certificados.extend(nuevos)
        messagebox.showinfo("OK", f"Se guardaron {len(nuevos)} certificado(s).", parent=win)
        win.destroy()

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


# ---------------- Calificar sesion (Saúl) ----------------
def fila_estrellas(contenedor, fila, texto):
    ttk.Label(contenedor, text=texto, font=("Segoe UI", 11, "bold"))\
        .grid(row=fila, column=0, pady=(10, 0))
    calificacion = tk.IntVar(value=0)
    marco = ttk.Frame(contenedor)
    marco.grid(row=fila + 1, column=0)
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
        e = ttk.Label(marco, text="☆", font=("Segoe UI", 28),
                      foreground=C4, cursor="hand2")
        e.pack(side="left", padx=2)
        e.bind("<Enter>", lambda ev, n=i + 1: pintar(n))
        e.bind("<Button-1>", lambda ev, n=i + 1: elegir(n))
        estrellas.append(e)
    marco.bind("<Leave>", lambda ev: pintar(calificacion.get()))
    return calificacion


def open_form_calificar(parent: tk.Tk):
    nombre = datos.usuario["nombre"]
    pendientes = [h for h in datos.historial
                  if h["alumno"] == nombre and h["asistencia"] == "Sí" and h["calificacion"] is None]
    if len(pendientes) == 0:
        messagebox.showinfo("Calificar", "No tienes sesiones pendientes por calificar.")
        return None

    win = tk.Toplevel(parent)
    win.title("Califica la sesión")
    win.resizable(False, False)
    aplicar_paleta(win, C2)

    card = ttk.Frame(win, padding=(34, 26))
    card.pack(expand=True, padx=24, pady=24)
    card.columnconfigure(0, weight=1)

    ttk.Label(card, text="Califica la sesión", style="Titulo.TLabel")\
        .grid(row=0, column=0, pady=(0, 12))

    cmb = ttk.Combobox(card, state="readonly", width=34,
                       values=[f"{h['fecha']:%d/%m} - {h['tutor']} ({h['tema']})"
                               for h in pendientes])
    cmb.grid(row=1, column=0, pady=(0, 10))
    cmb.current(0)

    foto = tk.Canvas(card, width=90, height=90, bg=BLANCO, highlightthickness=0)
    foto.grid(row=2, column=0)
    lbl_tutor = ttk.Label(card, font=("Segoe UI", 13, "bold"))
    lbl_tutor.grid(row=3, column=0, pady=(6, 0))

    def mostrar_tutor(e=None):
        tutor = pendientes[cmb.current()]["tutor"]
        iniciales = "".join(p[0] for p in tutor.split()[:2])
        foto.delete("all")
        foto.create_oval(4, 4, 86, 86, fill=C4, outline=C3, width=2)
        foto.create_text(45, 45, text=iniciales, fill=C1, font=("Segoe UI", 20, "bold"))
        lbl_tutor.config(text=tutor)

    cmb.bind("<<ComboboxSelected>>", mostrar_tutor)
    mostrar_tutor()

    claridad = fila_estrellas(card, 4, "Claridad")
    puntualidad = fila_estrellas(card, 6, "Puntualidad")

    ttk.Label(card, text="Retroalimentación", font=("Segoe UI", 11, "bold"))\
        .grid(row=8, column=0, sticky="w", pady=(14, 4))
    txt_retro = tk.Text(card, width=36, height=4, wrap="word", bg=BLANCO, fg=C4,
                        insertbackground=C1, relief="flat", font=("Segoe UI", 11),
                        highlightthickness=1, highlightbackground=C4,
                        highlightcolor=C3, padx=8, pady=8)
    txt_retro.grid(row=9, column=0, sticky="ew")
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
        if claridad.get() == 0 or puntualidad.get() == 0:
            messagebox.showerror("Error", "Selecciona de 1 a 5 estrellas en las dos.", parent=win)
            return
        retro = "" if vacio["placeholder"] else txt_retro.get("1.0", "end").strip()
        sesion = pendientes[cmb.current()]
        sesion["calificacion"] = (claridad.get() + puntualidad.get()) / 2
        sesion["retro"] = retro

        # nuevo promedio del tutor: el anterior pesa como una sesion mas
        tutor = datos.buscar_tutor(sesion["tutor"])
        if tutor is not None:
            if tutor["calificacion"] == 0:
                tutor["calificacion"] = sesion["calificacion"]
            else:
                tutor["calificacion"] = round((tutor["calificacion"] + sesion["calificacion"]) / 2, 1)

        messagebox.showinfo(":3", "Datos guardados. ¡Gracias por calificar!", parent=win)
        win.destroy()

    ttk.Button(card, text="Guardar", command=validar_y_guardar)\
        .grid(row=10, column=0, sticky="ew", pady=(18, 0))

    cerrar = ttk.Label(card, text="cerrar", style="Link.TLabel", cursor="hand2")
    cerrar.grid(row=11, column=0, pady=(12, 0))
    cerrar.bind("<Button-1>", lambda e: win.destroy())

    return win
