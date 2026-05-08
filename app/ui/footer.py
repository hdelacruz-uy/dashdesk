from tkinter import ttk


class Footer(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, style="Header.TFrame")

        self.pack(fill="x")

        left = ttk.Label(self, text="Nombre 1", padding=8)
        center = ttk.Label(self, text="Nombre 2", padding=8)
        right = ttk.Label(self, text="Nombre 3", padding=8)

        left.pack(side="left")
        center.pack(side="left", expand=True)
        right.pack(side="right")