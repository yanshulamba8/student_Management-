"""
==========================================================
Student Management System
Futuristic Login Window
==========================================================
"""

import customtkinter as ctk
from tkinter import messagebox

from dao import dao
from config import *

# Assuming you will refactor Dashboard similarly
from gui.dashboard import Dashboard 

class Login:
    def __init__(self):
        # Initialize CustomTkinter
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.root = ctk.CTk()
        self.root.title(APP_NAME)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
        
        # Set absolute background color
        self.root.configure(fg_color=BACKGROUND)
        self.root.resizable(False, False)

        self.username_var = ctk.StringVar()
        self.password_var = ctk.StringVar()

        self.build_ui()
        self.root.mainloop()

    # =====================================================
    # UI
    # =====================================================
    def build_ui(self):
        # Center futuristic glowing card
        self.card = ctk.CTkFrame(
            self.root,
            width=450,
            height=500,
            corner_radius=20,
            fg_color=CARD,
            border_width=2,
            border_color=PRIMARY_DARK
        )
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        self.card.pack_propagate(False)

        # Title Label (Neon Cyan)
        title = ctk.CTkLabel(
            self.card,
            text="SYSTEM ACCESS",
            font=TITLE_FONT,
            text_color=PRIMARY
        )
        title.pack(pady=(40, 10))

        subtitle = ctk.CTkLabel(
            self.card,
            text="Administrator Authorization",
            font=HEADER_FONT,
            text_color=TEXT_DIM
        )
        subtitle.pack()

        # Username Input
        self.username_entry = ctk.CTkEntry(
            self.card,
            textvariable=self.username_var,
            font=NORMAL_FONT,
            placeholder_text="Enter Username...",
            width=300,
            height=45,
            corner_radius=10,
            border_width=1,
            border_color=BORDER,
            fg_color=SECONDARY,
            text_color=TEXT
        )
        self.username_entry.pack(pady=(40, 20))

        # Password Input
        self.password_entry = ctk.CTkEntry(
            self.card,
            textvariable=self.password_var,
            show="*",
            font=NORMAL_FONT,
            placeholder_text="Enter Passcode...",
            width=300,
            height=45,
            corner_radius=10,
            border_width=1,
            border_color=BORDER,
            fg_color=SECONDARY,
            text_color=TEXT
        )
        self.password_entry.pack(pady=(0, 40))

        # Login Button (Neon styling)
        self.login_btn = ctk.CTkButton(
            self.card,
            text="INITIALIZE LOGIN",
            font=BUTTON_FONT,
            fg_color=PRIMARY,
            text_color=BLACK, # Black text on cyan looks very sci-fi
            hover_color=SUCCESS, # Changes to green on hover
            corner_radius=10,
            width=300,
            height=45,
            command=self.login
        )
        self.login_btn.pack()

        self.root.bind("<Return>", lambda event: self.login())

    # =====================================================
    # LOGIN LOGIC
    # =====================================================
    def login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()

        if username == "":
            messagebox.showwarning("Warning", "Authentication failed: Missing username.")
            self.username_entry.focus()
            return
        if password == "":
            messagebox.showwarning("Warning", "Authentication failed: Missing passcode.")
            self.password_entry.focus()
            return

        user = dao.login(username, password)

        if user is None:
            messagebox.showerror("Access Denied", "Invalid credentials. Intrusion logged.")
            self.password_var.set("")
            self.password_entry.focus()
            return

        messagebox.showinfo("Access Granted", f"Welcome to the mainframe, {user.full_name}.")
        self.root.withdraw()
        
        Dashboard(user) # Uncomment when dashboard is refactored

# ==========================================================
# MAIN
# ==========================================================
if __name__ == "__main__":
    Login()