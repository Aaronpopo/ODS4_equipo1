import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import date
from app import datos
from app.estilos import C1, C2, C3, C4, BLANCO, GRIS, aplicar_paleta, limpiar, poner_logo
from app.win_form import open_win_form, open_form_calificar, open_form_disponibilidad
from app.win_list import open_win_list
from app.win_table import open_win_table
from app.win_canvas import open_win_canvas

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]
DIAS_LARGO = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def cuando(fecha):
    dias = (fecha - date.today()).days
    if dias == 0:
        return "Hoy"
    if dias == 1:
        return "Mañana"
    if dias < 0:
        return f"Hace {-dias} días"
    return f"En {dias} días"


def open_win_home(root, al_cerrar_sesion):
    limpiar(root)
    root.title("StudyLink")
    root.geometry("1040x640")
    root.minsize(940, 580)
    aplicar_paleta(root)

    usuario = datos.usuario
    perfil = usuario["perfil"]

    menu = tk.Frame(root, bg=C1, width=220)
    menu.pack(side="left", fill="y")
    menu.pack_propagate(False)

    contenido = tk.Frame(root, bg=BLANCO)
    contenido.pack(side="right", expand=True, fill="both")

    logo = poner_logo(menu, 7, bg=C1)
    if logo is not None:
        logo.pack(pady=(24, 0))
    tk.Label(menu, text="StudyLink", font=("Segoe UI", 22, "bold"), bg=C1, fg=BLANCO)\
        .pack(pady=(6 if logo is not None else 28, 2))
    tk.Label(menu, text=usuario["nombre"], font=("Segoe UI", 11, "bold"), bg=C1, fg=BLANCO)\
        .pack()
    tk.Label(menu, text=perfil, font=("Segoe UI", 10), bg=C1, fg=C4).pack(pady=(0, 26))

    def abrir(funcion, *args):
        # abre una ventana y al cerrarla se actualiza el inicio
        w = funcion(root, *args)
        if w is not None:
            w.bind("<Destroy>", lambda e: refrescar() if e.widget == w else None)

    def refrescar():
        try:
            if contenido.winfo_exists():
                inicio()
        except tk.TclError:
            pass

    def boton_menu(texto, comando):
        b = tk.Button(menu, text=texto, command=comando, bg=C1, fg=BLANCO,
                      activebackground=C3, activeforeground=BLANCO, relief="flat", bd=0,
                      anchor="w", padx=24, font=("Segoe UI", 11), cursor="hand2")
        b.pack(fill="x", ipady=7)
        b.bind("<Enter>", lambda e: b.config(bg=C2))
        b.bind("<Leave>", lambda e: b.config(bg=C1))
        return b

    def tarjeta(padre, titulo):
        marco = tk.Frame(padre, bg=BLANCO, highlightbackground=C4, highlightthickness=1)
        interior = tk.Frame(marco, bg=BLANCO, padx=16, pady=12)
        interior.pack(fill="both", expand=True)
        tk.Label(interior, text=titulo, bg=BLANCO, fg=C2, font=("Segoe UI", 13, "bold"))\
            .pack(anchor="w", pady=(0, 6))
        return marco, interior

    def publicar_aviso():
        texto = simpledialog.askstring("Nuevo aviso", "Mensaje para los alumnos:", parent=root)
        if texto and texto.strip():
            datos.avisos.insert(0, {"de": "Prof. " + usuario["nombre"], "fecha": date.today(),
                                    "texto": texto.strip()})
            inicio()

    def inicio():
        limpiar(contenido)
        hoy = date.today()

        cab = tk.Frame(contenido, bg=BLANCO)
        cab.pack(fill="x", padx=28, pady=(24, 10))
        tk.Label(cab, text=f"¡Hola, {usuario['nombre'].split()[0]}!", bg=BLANCO, fg=C1,
                 font=("Segoe UI", 24, "bold")).pack(anchor="w")
        tk.Label(cab, text=f"Hoy es {DIAS_LARGO[hoy.weekday()]} {hoy.day} de {MESES[hoy.month - 1]}",
                 bg=BLANCO, fg=C3, font=("Segoe UI", 11)).pack(anchor="w")

        cuerpo = tk.Frame(contenido, bg=BLANCO)
        cuerpo.pack(fill="both", expand=True, padx=28)
        cuerpo.columnconfigure(0, weight=1, uniform="col")
        cuerpo.columnconfigure(1, weight=1, uniform="col")
        cuerpo.rowconfigure(0, weight=1)

        # ---- avisos de profesores ----
        marco, caja = tarjeta(cuerpo, "Avisos de profesores")
        marco.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        for aviso in datos.avisos[:4]:
            tk.Label(caja, text=f"{aviso['de']} · {cuando(aviso['fecha'])}", bg=BLANCO, fg=C3,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w")
            tk.Label(caja, text=aviso["texto"], bg=BLANCO, fg=C1, font=("Segoe UI", 10),
                     wraplength=330, justify="left").pack(anchor="w", pady=(0, 8))
        if perfil == "Profesor":
            ttk.Button(caja, text="Publicar aviso", style="Sec.TButton",
                       command=publicar_aviso).pack(anchor="w", pady=(4, 0))

        # ---- proximas asesorias ----
        marco, caja = tarjeta(cuerpo, "Próximas asesorías")
        marco.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        proximas = []
        for a in datos.agenda:
            if datos.es_mio(a) and a["fecha"] >= hoy:
                proximas.append(a)
        proximas.sort(key=lambda a: (a["fecha"], datos.BLOQUES.index(a["hora"])))
        if len(proximas) == 0:
            tk.Label(caja, text="No tienes asesorías agendadas.", bg=BLANCO, fg=C4)\
                .pack(anchor="w")
        for a in proximas[:4]:
            fila = tk.Frame(caja, bg=BLANCO)
            fila.pack(fill="x", pady=3)
            etiqueta = cuando(a["fecha"])
            tk.Label(fila, text=etiqueta, width=9, bg=C3 if etiqueta == "Hoy" else GRIS,
                     fg=BLANCO if etiqueta == "Hoy" else C2,
                     font=("Segoe UI", 9, "bold")).pack(side="left", ipady=8)
            con = a["tutor"] if perfil == "Alumno" else a["alumno"]
            tk.Label(fila, text=f"{a['materia']} · {a['tema']}\n"
                                f"{a['hora']} h con {con} · {a['lugar']}",
                     bg=BLANCO, fg=C1, font=("Segoe UI", 10), justify="left")\
                .pack(side="left", padx=10)

        # ---- accesos directos ----
        tk.Label(contenido, text="Accesos directos", bg=BLANCO, fg=C2,
                 font=("Segoe UI", 13, "bold")).pack(anchor="w", padx=28, pady=(16, 6))
        accesos = tk.Frame(contenido, bg=BLANCO)
        accesos.pack(fill="x", padx=28, pady=(0, 24))

        pendientes = 0
        for s in datos.solicitudes:
            if s["estado"] == "Pendiente" and s["tutor"] in ("", usuario["nombre"]):
                pendientes += 1

        lista_accesos = [("Buscar tutor", "Directorio por materia",
                          lambda: abrir(open_win_table, 0)),
                         ("Grupos de estudio", f"{len(datos.grupos)} activos",
                          lambda: abrir(open_win_list, 0))]
        if perfil == "Alumno":
            lista_accesos.append(("Mis temas", f"{len(datos.temas)} por reforzar",
                                  lambda: abrir(open_win_list, 1)))
            lista_accesos.append(("Calificar sesión", "Claridad y puntualidad",
                                  lambda: abrir(open_form_calificar)))
        else:
            lista_accesos.append(("Solicitudes", f"{pendientes} pendientes",
                                  lambda: abrir(open_win_list, 2)))
            lista_accesos.append(("Disponibilidad", "Mis bloques libres",
                                  lambda: abrir(open_form_disponibilidad)))
        lista_accesos.append(("Mi progreso", "Horas y temas", lambda: abrir(open_win_canvas, 2)))

        for i, (titulo, detalle, comando) in enumerate(lista_accesos):
            accesos.columnconfigure(i, weight=1, uniform="acc")
            caja = tk.Frame(accesos, bg=GRIS, cursor="hand2", padx=12, pady=12)
            caja.grid(row=0, column=i, sticky="nsew", padx=4)
            t = tk.Label(caja, text=titulo, bg=GRIS, fg=C2, font=("Segoe UI", 11, "bold"))
            t.pack(anchor="w")
            d = tk.Label(caja, text=detalle, bg=GRIS, fg=C3, font=("Segoe UI", 9))
            d.pack(anchor="w")
            for pieza in (caja, t, d):
                pieza.bind("<Button-1>", lambda e, c=comando: c())
                pieza.bind("<Enter>", lambda e, w=(caja, t, d): [x.config(bg=C4) for x in w])
                pieza.bind("<Leave>", lambda e, w=(caja, t, d): [x.config(bg=GRIS) for x in w])

        # recordatorio automatico (solo una vez por sesion)
        if not usuario["recordado"] and len(proximas) > 0 and (proximas[0]["fecha"] - hoy).days <= 1:
            usuario["recordado"] = True
            a = proximas[0]
            root.after(500, lambda: messagebox.showinfo(
                "Recordatorio",
                f"{cuando(a['fecha'])} tienes asesoría de {a['materia']} "
                f"a las {a['hora']} h en {a['lugar']}.", parent=root))

    def cerrar_sesion():
        if messagebox.askyesno("Cerrar sesión", "¿Seguro que quieres salir de tu cuenta?"):
            al_cerrar_sesion()

    boton_menu("Inicio", inicio)
    boton_menu("Formularios", lambda: abrir(open_win_form))
    boton_menu("Grupos y listas", lambda: abrir(open_win_list, 0))
    boton_menu("Directorio de tutores", lambda: abrir(open_win_table, 0))
    boton_menu("Pizarra y progreso", lambda: abrir(open_win_canvas, 0))

    tk.Button(menu, text="Salir", command=root.destroy, bg=C1, fg=C4, relief="flat", bd=0,
              activebackground=C2, activeforeground=BLANCO, font=("Segoe UI", 10),
              cursor="hand2").pack(side="bottom", fill="x", pady=(0, 16))
    tk.Button(menu, text="Cerrar sesión", command=cerrar_sesion, bg=C1, fg=C4, relief="flat",
              bd=0, activebackground=C2, activeforeground=BLANCO, font=("Segoe UI", 10),
              cursor="hand2").pack(side="bottom", fill="x")

    inicio()
