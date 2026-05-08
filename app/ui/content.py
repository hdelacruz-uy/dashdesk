from tkinter import ttk


class Content(ttk.Frame):
    def __init__(self, main):
        super().__init__(main, style="Content.TFrame")
        self.pack(fill="both", expand=True)