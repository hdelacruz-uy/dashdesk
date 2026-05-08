from app.styles import themes
from app.ui.content import Content
from app.ui.footer import Footer
from app.ui.header import Header
import tkinter as tk
from app.utils.config import *

class Desktop:
    def __init__(self,root): #constructor

        self.root = root
        self.root.app = self
        self.footer = None
        self.content = None
        self.header = None
        self.main = None
        #themes.configure_styles("dark")

        self.root.title("Form_base de Archivos")
        self.config = load_config()
        self.current_theme = self.config["theme"]
        themes.configure_styles(self.current_theme)

        self.config_ventana_inicial()
        self.create_layout()
    def config_ventana_inicial(self):
        """
        configura la pantalla
        frente a distintos tamaños de pantalla.
        """
        # Obtiene dimensiones de la pantalla
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Calcula tamaño inicial (80% de la pantalla)
        width = int(screen_width * 0.8)
        height = int(screen_height * 0.8)

        # Aplica tamaño inicial
        self.root.geometry(f"{width}x{height}")

        # Define tamaño mínimo permitido
        self.root.minsize(800, 600)

    def create_layout(self):
        """
        ------- Bar nav -----
        -      content      -
        ------- footer ------
        """
        theme = themes.get_theme("dark")  # o el actual
        self.root.configure(bg=theme["BG"])
        # Creo un contenedor dentro de la ventana root, main es la nueva ventana contenedora
        self.main = tk.Frame(self.root, bg=theme["BG"])
        self.main.pack(fill="both",expand=True,padx=10,pady=10)# la ubico
        #contenedores secundarios

        # Header
        self.header = Header(self.main)#contenedor de los menu
        self.header.pack(fill="x")


        # Content (zona dinámica)
        self.content = Content(self.main)
        self.content.pack(fill="both", expand=True)

        # Footer
        self.footer = Footer(self.main)
        self.footer.pack(fill="x")

    def run(self):#inicia el programa
        """ Inicia el loop principal de la aplicación. """
        self.root.mainloop()

    def cambiar_tema(self, tema):
        themes.configure_styles(tema)
        theme = themes.get_theme(tema)

        self.root.configure(bg=theme["BG"])
        self.main.configure(bg=theme["BG"])

        #guardar config
        self.config["theme"] = tema
        save_config(self.config)