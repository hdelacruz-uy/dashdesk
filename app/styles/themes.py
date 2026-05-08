
from tkinter import ttk

# =========================
# THEMES
# =========================

THEMES = {

    "dark": {
        "BG": "#1E1E1E",
        "PANEL": "#2D2D30",
        "TEXT": "#FFFFFF",
        "ACCENT": "#4EC9B0",
    },

    "light": {
        "BG": "#F5F5F5",
        "PANEL": "#EDEDED",
        "TEXT": "#1E1E1E",
        "ACCENT": "#007ACC",
    },

    "manzo": {
        "BG": "#D9FCF0",
        "PANEL": "#B2F0DC",
        "TEXT": "#0F2E2E",
        "ACCENT": "#1BAC9C",
    }

}


# =========================
# STYLES
# =========================

def configure_styles(theme_name="dark"):

    style = ttk.Style()
    style.theme_use("clam")
    theme = THEMES[theme_name]

    # FRAME
    style.configure(
        "TFrame",
        background=theme["BG"]
    )

    # LABEL
    style.configure(
        "TLabel",
        background=theme["BG"],
        foreground=theme["TEXT"]
    )

    # BUTTON
    style.configure(
        "TButton",
        background=theme["PANEL"],
        foreground=theme["TEXT"]
    )
    #RADIO BUTTON
    style.configure(
        "TRadiobutton",
        background=theme["BG"],
        foreground=theme["TEXT"]
    )

    #SEPARATOR
    style.configure(
        "TSeparator",
        background=theme["ACCENT"]
    )
    style.configure(
        "Main.TFrame",
        background=theme["BG"]
    )



def get_theme(theme_name):
    return THEMES[theme_name]