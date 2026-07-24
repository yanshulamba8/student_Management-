"""
==========================================================
Student Management System
Reusable Widgets
==========================================================
"""

import tkinter as tk
from tkinter import ttk

from config import *


# ==========================================================
# TITLE LABEL
# ==========================================================

class TitleLabel(tk.Label):

    def __init__(self, parent, text):

        super().__init__(

            parent,

            text=text,

            bg=WHITE,

            fg=PRIMARY,

            font=TITLE_FONT

        )


# ==========================================================
# HEADER LABEL
# ==========================================================

class HeaderLabel(tk.Label):

    def __init__(self, parent, text):

        super().__init__(

            parent,

            text=text,

            bg=WHITE,

            fg=TEXT,

            font=HEADER_FONT

        )


# ==========================================================
# NORMAL BUTTON
# ==========================================================

class PrimaryButton(tk.Button):

    def __init__(

        self,

        parent,

        text,

        command=None

    ):

        super().__init__(

            parent,

            text=text,

            command=command,

            bg=PRIMARY,

            fg="white",

            activebackground=PRIMARY_DARK,

            activeforeground="white",

            bd=0,

            cursor="hand2",

            font=BUTTON_FONT,

            padx=10,

            pady=8

        )


# ==========================================================
# SUCCESS BUTTON
# ==========================================================

class SuccessButton(tk.Button):

    def __init__(

        self,

        parent,

        text,

        command=None

    ):

        super().__init__(

            parent,

            text=text,

            command=command,

            bg=SUCCESS,

            fg="white",

            bd=0,

            cursor="hand2",

            font=BUTTON_FONT

        )


# ==========================================================
# DANGER BUTTON
# ==========================================================

class DangerButton(tk.Button):

    def __init__(

        self,

        parent,

        text,

        command=None

    ):

        super().__init__(

            parent,

            text=text,

            command=command,

            bg=DANGER,

            fg="white",

            bd=0,

            cursor="hand2",

            font=BUTTON_FONT

        )


# ==========================================================
# ENTRY
# ==========================================================

class EntryBox(ttk.Entry):

    def __init__(

        self,

        parent,

        variable

    ):

        super().__init__(

            parent,

            textvariable=variable,

            font=NORMAL_FONT

        )


# ==========================================================
# COMBOBOX
# ==========================================================

class ComboBox(ttk.Combobox):

    def __init__(

        self,

        parent,

        variable,

        values

    ):

        super().__init__(

            parent,

            textvariable=variable,

            values=values,

            state="readonly",

            font=NORMAL_FONT

        )


# ==========================================================
# CARD
# ==========================================================

class Card(tk.Frame):

    def __init__(

        self,

        parent

    ):

        super().__init__(

            parent,

            bg=WHITE,

            bd=1,

            relief="ridge"

        )


# ==========================================================
# TREEVIEW STYLE
# ==========================================================

def apply_treeview_style():

    style = ttk.Style()

    style.theme_use("clam")

    style.configure(

        "Treeview",

        rowheight=TABLE_ROW_HEIGHT,

        font=NORMAL_FONT

    )

    style.configure(

        "Treeview.Heading",

        font=BUTTON_FONT

    )


# ==========================================================
# CENTER WINDOW
# ==========================================================

def center_window(

    window,

    width,

    height

):

    screen_width = window.winfo_screenwidth()

    screen_height = window.winfo_screenheight()

    x = (screen_width // 2) - (width // 2)

    y = (screen_height // 2) - (height // 2)

    window.geometry(

        f"{width}x{height}+{x}+{y}"

    )