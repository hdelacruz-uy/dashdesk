import tkinter as tk
from app.ui.desktop import *


def main():
    root = tk.Tk()



    app = Desktop(root)
    app.run()

if __name__ == '__main__':
    main()