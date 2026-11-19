import tkinter as tk
from app.estilos import cargar_logo
from app.win_login import open_win_login
from app.win_home import open_win_home


def main():
    root = tk.Tk()
    root.title("StudyLink")

    # icono de la app (barra de tareas y todas las ventanas)
    icono = cargar_logo(root, 8)
    if icono is not None:
        root.iconphoto(True, icono)
        root.icono = icono

    def mostrar_login():
        open_win_login(root, mostrar_home)

    def mostrar_home():
        open_win_home(root, mostrar_login)

    mostrar_login()
    root.mainloop()


if __name__ == "__main__":
    main()
