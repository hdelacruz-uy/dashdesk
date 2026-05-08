
import tkinter as tk
from tkinter import ttk


class Preferencias(tk.Toplevel):

    def __init__(self, parent, callback_tema):
        super().__init__(parent)
        self.opcion_busqueda = None
        self.footer = None
        self.main = None
        self.parent=parent
        self.callback_tema = callback_tema
        self.config_ventana_inicial()
        self.crear_layout()

    def config_ventana_inicial(self):
        self.title("Preferencias")
        self.geometry("800x600")

        #queda asociada a la principal
        self.transient(self.parent)

        # bloquea interacción con otras ventanas
        self.grab_set()

        # siempre encima
        self.attributes("-topmost", True)



    def crear_layout(self):
        self.main = ttk.Frame(self)
        self.main.pack(fill="both", expand=True, padx=10, pady=10)  # la ubico

        self.main.rowconfigure(0, weight=1)
        self.main.rowconfigure(1, weight=0)

        self.main.columnconfigure(0, weight=1)



        content = ttk.Frame(self.main)
        content.grid(row=0, column=0, sticky="nsew", padx=10, pady=5)

        content.rowconfigure(0, weight=0)
        content.rowconfigure(1, weight=0)

        content.columnconfigure(0, weight=0)  # labels
        content.columnconfigure(1, weight=0)  # entry
        content.columnconfigure(2, weight=0)  # vacio
        content.columnconfigure(3, weight=1)  # buttons

        ttk.Label(content, text="Tema").grid(row=0, column=0,pady=10, sticky="new")

        self.opcion_busqueda = tk.StringVar(value="nombre")

        ttk.Button(content, text="Dark",command=lambda: self.seleccionar_tema("dark")).grid(row=1, column=0,padx=10,sticky="new")
        ttk.Button(content, text="Ligth",command=lambda: self.seleccionar_tema("light")).grid(row=1, column=1,padx=10, sticky="new")
        ttk.Button(content, text="Manso",command=lambda: self.seleccionar_tema("manzo")).grid(row=1, column=2,padx=10, sticky="new")

        ttk.Separator(content, orient="horizontal",style="TSeparator").grid(row=2, column=0,columnspan=4,padx=10, pady=20,sticky="ew",)
        ttk.Label(content, text="Otro").grid(row=3, column=0, pady=10, sticky="new")

        # Footer
        foo = ttk.Frame(self.main)
        foo.grid(row=1, column=0, sticky="e", padx=10, pady=10)

        foo.columnconfigure(0, weight=0)
        foo.columnconfigure(1, weight=0)
        foo.columnconfigure(2, weight=0)
        foo.rowconfigure(0, weight=0)

       # ttk.Button(foo, text="Aplicar", command=self.destroy).grid(row=0, column=0,padx=5, sticky="ew")
       # ttk.Button(foo, text="Aceptar", command=self.destroy).grid(row=0, column=1,padx=5, sticky="ew")
        ttk.Button(foo, text="Cerrar", command=self.destroy).grid(row=0, column=2,padx=5, sticky="ew")


    def seleccionar_tema(self, tema):
        # 1. avisar al Desktop
        self.callback_tema(tema)

        # 2. opcional: cerrar ventana
        # self.destroy()

