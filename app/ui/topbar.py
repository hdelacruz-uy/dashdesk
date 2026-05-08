
from tkinter import ttk
import tkinter as tk
from app.ui.preferencias import Preferencias
class Topbar:
    def __init__(self, parent, left, right):
        self.menu_edicion = None
        self.menu_archivo = None
        self.parent = parent
        self.left = left
        self.right = right

    def top_bar(self):
        top_bar = ttk.Frame(self.left,style="Header.TFrame")
        top_bar.pack(fill="x")

        top_bar_right = ttk.Frame(self.right,style="Header.TFrame")
        top_bar_right.pack(fill="x")

        menu_btn_archivo = ttk.Menubutton(top_bar, text="Archivo",style="Primary.TButton")
        menu_btn_archivo.pack(side="left", padx=10, pady=10)

        menu_btn_edicion = ttk.Menubutton(top_bar, text="Edición", style="Primary.TButton")
        menu_btn_edicion.pack(side="left", padx=10, pady=10)

        # GUARDAR REFERENCIA
        self.menu_archivo = tk.Menu(menu_btn_archivo, tearoff=0,background="white")
        self.menu_archivo.add_command(label="Abrir")
        self.menu_archivo.add_command(label="Cerrar")

        menu_btn_archivo.config(menu=self.menu_archivo)

        self.menu_edicion = tk.Menu(menu_btn_edicion, tearoff=0, background="white")
        self.menu_edicion.add_command(label="Preferencias",command=self.open_preferencias)

        menu_btn_edicion.config(menu=self.menu_edicion)

        btn = ttk.Button(top_bar_right, text="Salir",style="Primary.TButton")
        btn.pack(side="right", padx=10, pady=10)

    def open_preferencias(self):
        app = self.parent.winfo_toplevel().app
        Preferencias(self.parent, app.cambiar_tema)
