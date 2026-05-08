
from tkinter import ttk
from app.ui.topbar import Topbar

class Header(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, style="Header.TFrame")

        self.pack(fill="x")

        self.left = ttk.Frame(self)
        self.left.pack(side="left", fill="both", expand=True)

        self.right = ttk.Frame(self)
        self.right.pack(side="right")

        self.build()

    def build(self):
        menus = Topbar(self, self.left, self.right)
        menus.top_bar()