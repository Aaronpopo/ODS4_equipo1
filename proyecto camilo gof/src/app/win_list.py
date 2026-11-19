import tkinter as tk
from tkinter import ttk, messagebox
from app import datos
from app.estilos import C1, C3, C4, BLANCO, aplicar_paleta


def crear_listbox(padre):
    return tk.Listbox(padre, height=12, font=("Segoe UI", 10), bg=BLANCO, fg=C1,
                      selectbackground=C3, selectforeground=BLANCO, activestyle="none",
                      relief="flat", highlightthickness=1, highlightbackground=C4,
                      highlightcolor=C3)


def open_win_list(parent: tk.Tk, pestana=0):
    win = tk.Toplevel(parent)
    win.title("Grupos y listas")
    win.geometry("760x500")
    win.minsize(680, 460)
    aplicar_paleta(win)

    tabs = ttk.Notebook(win)
    tabs.pack(fill="both", expand=True, padx=12, pady=(12, 0))

    tab_grupos(tabs)
    tab_temas(tabs)
    tab_solicitudes(tabs)
    tabs.select(pestana)

    ttk.Button(win, text="Cerrar", style="Sec.TButton", command=win.destroy)\
        .pack(pady=10, padx=12, anchor="e")
    return win


# ---------------- Grupos de estudio ----------------
def tab_grupos(tabs):
    frm = ttk.Frame(tabs, padding=12)
    tabs.add(frm, text="Grupos de estudio")
    frm.columnconfigure(0, weight=1)
    frm.rowconfigure(1, weight=1)
    nombre = datos.usuario["nombre"]

    arriba = ttk.Frame(frm)
    arriba.grid(row=0, column=0, sticky="ew", pady=(0, 6))
    ttk.Label(arriba, text="Círculos de repaso activos", style="Sub.TLabel").pack(side="left")
    filtro = ttk.Combobox(arriba, state="readonly", width=20, values=["Todas"] + datos.materias)
    filtro.set("Todas")
    filtro.pack(side="right")
    ttk.Label(arriba, text="Materia:").pack(side="right", padx=6)

    lb = crear_listbox(frm)
    lb.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

    lado = ttk.Frame(frm)
    lado.grid(row=1, column=1, sticky="n")
    ttk.Label(lado, text="Materia").pack(anchor="w")
    cmb_materia = ttk.Combobox(lado, state="readonly", values=datos.materias)
    cmb_materia.pack(fill="x")
    ttk.Label(lado, text="Tema").pack(anchor="w", pady=(4, 0))
    ent_tema = ttk.Entry(lado)
    ent_tema.pack(fill="x")
    ttk.Label(lado, text="Modalidad").pack(anchor="w", pady=(4, 0))
    cmb_modalidad = ttk.Combobox(lado, state="readonly", values=["Presencial", "En línea"])
    cmb_modalidad.pack(fill="x")
    ttk.Label(lado, text="Lugar o enlace").pack(anchor="w", pady=(4, 0))
    ent_lugar = ttk.Entry(lado)
    ent_lugar.pack(fill="x")

    visibles = []   # grupos que se ven en la lista (por el filtro)

    def refrescar(e=None):
        lb.delete(0, "end")
        visibles.clear()
        for g in datos.grupos:
            if filtro.get() == "Todas" or g["materia"] == filtro.get():
                marca = "✔ " if nombre in g["integrantes"] else "    "
                lb.insert("end", f"{marca}{g['materia']} · {g['tema']} · {g['modalidad']} "
                                 f"({g['lugar']}) · {len(g['integrantes'])}/{g['cupo']}")
                visibles.append(g)

    def seleccionado():
        sel = lb.curselection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecciona un grupo de la lista.", parent=frm)
            return None
        return visibles[sel[0]]

    def crear():
        tema = ent_tema.get().strip()
        lugar = ent_lugar.get().strip()
        if cmb_materia.get() == "" or tema == "" or cmb_modalidad.get() == "" or lugar == "":
            messagebox.showwarning("Aviso", "Llena materia, tema, modalidad y lugar.", parent=frm)
            return
        if cmb_modalidad.get() == "En línea" and not lugar.startswith("http"):
            messagebox.showerror("Error", "Para grupos en línea pon el enlace de la sala.",
                                 parent=frm)
            return
        datos.grupos.append({"materia": cmb_materia.get(), "tema": tema,
                             "modalidad": cmb_modalidad.get(), "lugar": lugar,
                             "integrantes": [nombre], "cupo": 8, "creador": nombre})
        ent_tema.delete(0, "end")
        ent_lugar.delete(0, "end")
        refrescar()

    def unirme():
        g = seleccionado()
        if g is None:
            return
        if nombre in g["integrantes"]:
            messagebox.showinfo("Info", "Ya estás en este grupo.", parent=frm)
        elif len(g["integrantes"]) >= g["cupo"]:
            messagebox.showwarning("Aviso", "El grupo ya está lleno.", parent=frm)
        else:
            g["integrantes"].append(nombre)
            refrescar()

    def salir():
        g = seleccionado()
        if g is None:
            return
        if nombre not in g["integrantes"]:
            messagebox.showinfo("Info", "No estás en este grupo.", parent=frm)
            return
        g["integrantes"].remove(nombre)
        refrescar()

    def eliminar():
        g = seleccionado()
        if g is None:
            return
        if g["creador"] != nombre and datos.usuario["perfil"] != "Profesor":
            messagebox.showerror("Error", "Solo quien creó el grupo puede eliminarlo.", parent=frm)
            return
        if messagebox.askyesno("Eliminar", f"¿Eliminar el grupo de {g['tema']}?", parent=frm):
            datos.grupos.remove(g)
            refrescar()

    ttk.Button(lado, text="Crear grupo", command=crear).pack(fill="x", pady=(10, 3))
    ttk.Button(lado, text="Unirme", style="Sec.TButton", command=unirme).pack(fill="x", pady=3)
    ttk.Button(lado, text="Salir del grupo", style="Sec.TButton", command=salir)\
        .pack(fill="x", pady=3)
    ttk.Button(lado, text="Eliminar", style="Sec.TButton", command=eliminar).pack(fill="x", pady=3)

    filtro.bind("<<ComboboxSelected>>", refrescar)
    refrescar()


# ---------------- Temas por reforzar ----------------
def tab_temas(tabs):
    frm = ttk.Frame(tabs, padding=12)
    tabs.add(frm, text="Mis temas")
    frm.columnconfigure(0, weight=1)
    frm.rowconfigure(1, weight=1)

    lbl_info = ttk.Label(frm, style="Sub.TLabel")
    lbl_info.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

    lb = crear_listbox(frm)
    lb.grid(row=1, column=0, rowspan=5, sticky="nsew", padx=(0, 10))

    ent_item = ttk.Entry(frm, width=26)
    ent_item.grid(row=1, column=1, sticky="new")

    def refrescar():
        lb.delete(0, "end")
        for t in datos.temas:
            lb.insert("end", "• " + t)
        lbl_info.config(text=f"Dudas para tu próxima tutoría: {len(datos.temas)} pendientes, "
                             f"{datos.temas_dominados} dominadas")

    def agregar():
        v = ent_item.get().strip()
        if not v:
            messagebox.showwarning("Aviso", "Escribe un tema para agregar.", parent=frm)
            return
        for t in datos.temas:
            if t.lower() == v.lower():
                messagebox.showinfo("Info", "Ese tema ya está en tu lista.", parent=frm)
                return
        datos.temas.append(v)
        ent_item.delete(0, "end")
        refrescar()

    def dominado():
        sel = lb.curselection()
        if sel:
            datos.temas.pop(sel[0])
            datos.temas_dominados += 1
            refrescar()

    def limpiar_tablero():
        if len(datos.temas) == 0:
            return
        if messagebox.askyesno("Limpiar", "¿Ya terminó el parcial? Se borrarán todos los temas.",
                               parent=frm):
            datos.temas.clear()
            refrescar()

    ttk.Button(frm, text="Agregar", command=agregar).grid(row=2, column=1, sticky="ew", pady=4)
    ttk.Button(frm, text="Ya lo domino", style="Sec.TButton", command=dominado)\
        .grid(row=3, column=1, sticky="ew", pady=4)
    ttk.Button(frm, text="Limpiar tablero", style="Sec.TButton", command=limpiar_tablero)\
        .grid(row=4, column=1, sticky="new", pady=4)
    ent_item.bind("<Return>", lambda e: agregar())
    refrescar()


# ---------------- Solicitudes ----------------
def tab_solicitudes(tabs):
    frm = ttk.Frame(tabs, padding=12)
    tabs.add(frm, text="Solicitudes")
    frm.columnconfigure(0, weight=1)
    frm.rowconfigure(1, weight=1)
    nombre = datos.usuario["nombre"]
    es_alumno = datos.usuario["perfil"] == "Alumno"

    texto = "Solicitudes que enviaste" if es_alumno else "Bandeja de solicitudes pendientes"
    ttk.Label(frm, text=texto, style="Sub.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 6))

    lb = crear_listbox(frm)
    lb.grid(row=1, column=0, rowspan=4, sticky="nsew", padx=(0, 10))
    visibles = []

    def refrescar():
        lb.delete(0, "end")
        visibles.clear()
        for s in datos.solicitudes:
            if es_alumno:
                if s["alumno"] != nombre:
                    continue
                txt = f"[{s['estado']}] {s['fecha']:%d/%m} {s['hora']} h · " \
                      f"{s['tutor'] or 'Cualquier tutor'} · {s['materia']}: {s['tema']}"
            else:
                if s["estado"] != "Pendiente" or s["tutor"] not in ("", nombre):
                    continue
                txt = f"{s['fecha']:%d/%m} {s['hora']} h · {s['alumno']} · " \
                      f"{s['materia']}: {s['tema']} ({s['modalidad']})"
            lb.insert("end", txt)
            visibles.append(s)
        if len(visibles) == 0:
            lb.insert("end", "  (no hay solicitudes)")

    def seleccionada():
        sel = lb.curselection()
        if not sel or sel[0] >= len(visibles):
            messagebox.showwarning("Aviso", "Selecciona una solicitud.", parent=frm)
            return None
        return visibles[sel[0]]

    def aceptar():
        s = seleccionada()
        if s is None:
            return
        for a in datos.agenda:
            if a["tutor"] == nombre and a["fecha"] == s["fecha"] and a["hora"] == s["hora"]:
                messagebox.showerror("Traslape", "Ya tienes una asesoría en ese horario.",
                                     parent=frm)
                return
        tutor = datos.buscar_tutor(nombre)
        if s["modalidad"] == "En línea":
            lugar = tutor["enlace"] if tutor and tutor["enlace"] else "Sala virtual"
        else:
            lugar = tutor["ubicacion"] if tutor else "Por definir"
        s["estado"] = "Aceptada"
        s["tutor"] = nombre
        datos.agenda.append({"fecha": s["fecha"], "hora": s["hora"], "alumno": s["alumno"],
                             "tutor": nombre, "materia": s["materia"], "tema": s["tema"],
                             "lugar": lugar})
        messagebox.showinfo("OK", f"Asesoría con {s['alumno']} agregada a tu agenda.", parent=frm)
        refrescar()

    def descartar():
        s = seleccionada()
        if s is None:
            return
        if es_alumno:
            if s["estado"] != "Pendiente":
                messagebox.showinfo("Info", "Solo puedes cancelar solicitudes pendientes.",
                                    parent=frm)
                return
            if messagebox.askyesno("Cancelar", "¿Cancelar esta solicitud?", parent=frm):
                s["estado"] = "Cancelada"
        else:
            if messagebox.askyesno("Descartar", f"¿Descartar la solicitud de {s['alumno']}?",
                                   parent=frm):
                s["estado"] = "Descartada"
        refrescar()

    if not es_alumno:
        ttk.Button(frm, text="Aceptar", command=aceptar).grid(row=1, column=1, sticky="new", pady=4)
        ttk.Button(frm, text="Descartar", style="Sec.TButton", command=descartar)\
            .grid(row=2, column=1, sticky="new", pady=4)
    else:
        ttk.Button(frm, text="Cancelar solicitud", style="Sec.TButton", command=descartar)\
            .grid(row=1, column=1, sticky="new", pady=4)
        ttk.Label(frm, text="Para pedir una asesoría\nve al Directorio de tutores.",
                  style="Chico.TLabel").grid(row=2, column=1, sticky="nw", pady=8)
    refrescar()
