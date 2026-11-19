# Datos de ejemplo en memoria.
# Todo lo de la app lee y escribe aqui, despues esto se cambia por lo que mande el servidor.
from datetime import date, timedelta

hoy = date.today()


def dia(n):
    return hoy + timedelta(days=n)


DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
BLOQUES = ["7-9", "9-11", "11-13", "13-15", "15-17", "17-19"]

usuario = {"nombre": "", "correo": "", "perfil": "", "recordado": False}

cuentas = [
    {"nombre": "Armando Gómez", "correo": "armando@tec.mx", "contra": "1234", "perfil": "Alumno"},
    {"nombre": "Mariana Torres", "correo": "mariana@tec.mx", "contra": "1234", "perfil": "Tutor par"},
    {"nombre": "Laura Reyes", "correo": "laura.reyes@tec.mx", "contra": "1234", "perfil": "Profesor"},
]

materias = ["Matemáticas", "Física", "Química", "Biología", "Programación", "Inglés",
            "Pensamiento Algorítmico"]

departamentos = ["Ciencias Básicas", "Computación", "Humanidades", "Ingeniería", "Idiomas"]

tutores = [
    {"nombre": "Mariana Torres", "tipo": "Tutor par", "materia": "Matemáticas",
     "horario": "Lun 9-11, Mié 9-11", "ubicacion": "Biblioteca piso 2",
     "enlace": "https://meet.google.com/mtr-mate-001", "calificacion": 4.8},
    {"nombre": "Luis Ortega", "tipo": "Tutor par", "materia": "Física",
     "horario": "Mar 11-13, Jue 11-13", "ubicacion": "Cubículo C-103",
     "enlace": "", "calificacion": 4.5},
    {"nombre": "Daniela Ruiz", "tipo": "Tutor par", "materia": "Química",
     "horario": "Lun 13-15, Vie 9-11", "ubicacion": "Sala virtual",
     "enlace": "https://meet.google.com/dru-quim-002", "calificacion": 4.9},
    {"nombre": "Carlos Mendoza", "tipo": "Tutor par", "materia": "Programación",
     "horario": "Mar 15-17, Jue 15-17", "ubicacion": "Laboratorio 4",
     "enlace": "https://meet.google.com/cme-prog-003", "calificacion": 4.2},
    {"nombre": "Laura Reyes", "tipo": "Profesor", "materia": "Pensamiento Algorítmico",
     "horario": "Mié 11-13", "ubicacion": "Cubículo A-210",
     "enlace": "https://teams.microsoft.com/l/laura-reyes", "calificacion": 4.7},
    {"nombre": "Jorge Salinas", "tipo": "Profesor", "materia": "Matemáticas",
     "horario": "Lun 7-9, Vie 7-9", "ubicacion": "Cubículo B-115",
     "enlace": "https://teams.microsoft.com/l/jorge-salinas", "calificacion": 4.1},
    {"nombre": "Sofía Luna", "tipo": "Tutor par", "materia": "Inglés",
     "horario": "Mié 17-19, Vie 15-17", "ubicacion": "Sala virtual",
     "enlace": "https://meet.google.com/slu-ingl-004", "calificacion": 4.6},
    {"nombre": "Diego Herrera", "tipo": "Tutor par", "materia": "Biología",
     "horario": "Jue 9-11", "ubicacion": "Cubículo C-101",
     "enlace": "", "calificacion": 3.9},
]

avisos = [
    {"de": "Prof. Laura Reyes", "fecha": dia(-1),
     "texto": "Recuerden que el avance del proyecto integrador se entrega el viernes."},
    {"de": "Prof. Jorge Salinas", "fecha": dia(-3),
     "texto": "Habrá asesoría grupal de derivadas el lunes en la biblioteca."},
    {"de": "Coordinación", "fecha": dia(-6),
     "texto": "Ya pueden registrarse como tutores par para este semestre."},
]

# "demo": True -> al iniciar sesion se le asigna al usuario que entra
agenda = [
    {"fecha": dia(0), "hora": "11-13", "alumno": "", "tutor": "", "materia": "Física",
     "tema": "Tiro parabólico", "lugar": "Cubículo C-103",
     "demo": True, "alumno_ej": "Ana Paredes", "tutor_ej": "Luis Ortega"},
    {"fecha": dia(1), "hora": "9-11", "alumno": "", "tutor": "", "materia": "Matemáticas",
     "tema": "Regla de la cadena", "lugar": "Biblioteca piso 2",
     "demo": True, "alumno_ej": "Pablo Ríos", "tutor_ej": "Mariana Torres"},
    {"fecha": dia(4), "hora": "15-17", "alumno": "", "tutor": "", "materia": "Programación",
     "tema": "Ciclos y listas", "lugar": "Laboratorio 4",
     "demo": True, "alumno_ej": "Ana Paredes", "tutor_ej": "Carlos Mendoza"},
]

historial = [
    {"fecha": dia(-33), "alumno": "", "tutor": "", "materia": "Matemáticas", "tema": "Límites",
     "asistencia": "Sí", "horas": 1.5, "calificacion": 5,
     "notas": "Repasar límites al infinito.", "demo": True,
     "alumno_ej": "Pablo Ríos", "tutor_ej": "Mariana Torres"},
    {"fecha": dia(-26), "alumno": "", "tutor": "", "materia": "Química", "tema": "Estequiometría",
     "asistencia": "Sí", "horas": 2, "calificacion": 4,
     "notas": "Le cuesta convertir gramos a moles, hacer más ejercicios.", "demo": True,
     "alumno_ej": "Ana Paredes", "tutor_ej": "Daniela Ruiz"},
    {"fecha": dia(-19), "alumno": "", "tutor": "", "materia": "Física", "tema": "Leyes de Newton",
     "asistencia": "No", "horas": 0, "calificacion": None,
     "notas": "No se presentó.", "demo": True,
     "alumno_ej": "Pablo Ríos", "tutor_ej": "Luis Ortega"},
    {"fecha": dia(-12), "alumno": "", "tutor": "", "materia": "Programación", "tema": "Funciones",
     "asistencia": "Sí", "horas": 1, "calificacion": 5,
     "notas": "Ya entiende parámetros, falta practicar return.", "demo": True,
     "alumno_ej": "Ana Paredes", "tutor_ej": "Carlos Mendoza"},
    {"fecha": dia(-8), "alumno": "", "tutor": "", "materia": "Matemáticas", "tema": "Derivadas",
     "asistencia": "Sí", "horas": 2, "calificacion": 4,
     "notas": "Reforzar regla del producto y del cociente.", "demo": True,
     "alumno_ej": "Pablo Ríos", "tutor_ej": "Mariana Torres"},
    {"fecha": dia(-2), "alumno": "", "tutor": "", "materia": "Programación", "tema": "Listas",
     "asistencia": "Sí", "horas": 1.5, "calificacion": None,
     "notas": "Practicar recorrer listas con for.", "demo": True,
     "alumno_ej": "Ana Paredes", "tutor_ej": "Carlos Mendoza"},
]

grupos = [
    {"materia": "Matemáticas", "tema": "Derivadas", "modalidad": "Presencial",
     "lugar": "Biblioteca piso 2", "integrantes": ["Pablo Ríos", "Ana Paredes", "Iván Soto"],
     "cupo": 8, "creador": "Pablo Ríos"},
    {"materia": "Programación", "tema": "Repaso parcial 2", "modalidad": "En línea",
     "lugar": "https://meet.google.com/rep-prog-p2", "integrantes": ["Ana Paredes"],
     "cupo": 10, "creador": "Ana Paredes"},
    {"materia": "Química", "tema": "Balanceo de ecuaciones", "modalidad": "Presencial",
     "lugar": "Cubículo C-102", "integrantes": ["Iván Soto", "Mía Ortiz", "Leo Cruz", "Ana Paredes"],
     "cupo": 5, "creador": "Mía Ortiz"},
]

temas = ["Regla de la cadena", "Ciclos while", "Balanceo de ecuaciones"]
temas_dominados = 4

solicitudes = [
    {"alumno": "Pablo Ríos", "tutor": "", "materia": "Matemáticas", "tema": "Integrales por partes",
     "fecha": dia(2), "hora": "9-11", "modalidad": "Presencial", "estado": "Pendiente"},
    {"alumno": "Ana Paredes", "tutor": "", "materia": "Programación", "tema": "Diccionarios",
     "fecha": dia(3), "hora": "15-17", "modalidad": "En línea", "estado": "Pendiente"},
    {"alumno": "Iván Soto", "tutor": "", "materia": "Física", "tema": "Energía cinética",
     "fecha": dia(5), "hora": "11-13", "modalidad": "Presencial", "estado": "Pendiente"},
]

cubiculos = {
    "C-101": {"zona": "Biblioteca", "ocupado": ["9-11"]},
    "C-102": {"zona": "Biblioteca", "ocupado": ["11-13", "13-15"]},
    "C-103": {"zona": "Biblioteca", "ocupado": ["11-13"]},
    "C-104": {"zona": "Biblioteca", "ocupado": []},
    "A-201": {"zona": "Aulas 2", "ocupado": ["7-9", "9-11"]},
    "A-202": {"zona": "Aulas 2", "ocupado": []},
    "A-210": {"zona": "Aulas 2", "ocupado": ["11-13"]},
    "B-115": {"zona": "Aulas 2", "ocupado": ["7-9"]},
    "Lab 4": {"zona": "Laboratorios", "ocupado": ["15-17"]},
    "Lab 5": {"zona": "Laboratorios", "ocupado": []},
}

disponibilidad = {}
certificados = []


def preparar_sesion():
    # pone los datos de ejemplo a nombre del que inicio sesion
    for r in agenda + historial:
        if r.get("demo"):
            if usuario["perfil"] == "Alumno":
                r["alumno"] = usuario["nombre"]
                r["tutor"] = r["tutor_ej"]
            else:
                r["alumno"] = r["alumno_ej"]
                r["tutor"] = usuario["nombre"]


def es_mio(registro):
    return usuario["nombre"] in (registro["alumno"], registro["tutor"])


def buscar_tutor(nombre):
    for t in tutores:
        if t["nombre"] == nombre:
            return t
    return None
