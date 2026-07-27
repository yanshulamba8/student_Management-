"""
==========================================================
Student Management System
Futuristic Dashboard
==========================================================
"""

import sys
import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

from config import *
from dao import dao

from gui.students import StudentWindow
from gui.fees import FeeWindow


class Dashboard:
    def __init__(self, user):
        self.user = user

        # Set up main window
        self.root = ctk.CTk()
        self.root.title(f"{APP_NAME} - Mainframe")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.configure(fg_color=BACKGROUND)
        
        # Override the "X" button to completely kill the app 
        # (prevents hidden login windows from running in the background)
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # ==========================================
        # TREEVIEW STYLING (FUTURISTIC)
        # ==========================================
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview", 
            background=CARD, 
            foreground=TEXT, 
            rowheight=35, 
            fieldbackground=CARD,
            bordercolor=BORDER,
            borderwidth=0
        )
        style.map('Treeview', background=[('selected', PRIMARY_DARK)])
        style.configure(
            "Treeview.Heading", 
            background=SECONDARY, 
            foreground=PRIMARY,
            font=HEADER_FONT,
            relief="flat"
        )

        self.create_sidebar()
        self.create_header()
        self.create_cards()
        self.create_recent_tables()
        self.load_dashboard()
        
        # Maximize the window (works best on Windows)
        try:
            self.root.state("zoomed")
        except:
            pass

        self.root.mainloop()

    # =====================================================
    # SIDEBAR
    # =====================================================
    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self.root,
            fg_color=SECONDARY,
            width=220,
            corner_radius=0
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="SMS\nTERMINAL",
            text_color=PRIMARY,
            font=TITLE_FONT
        ).pack(pady=(30, 40))

        self.student_btn = ctk.CTkButton(
            self.sidebar,
            text="STUDENT DATABASE",
            font=BUTTON_FONT,
            fg_color=PRIMARY,
            text_color=BLACK,
            hover_color=SUCCESS,
            height=45,
            command=self.open_students
        )
        self.student_btn.pack(fill="x", padx=15, pady=10)

        self.fee_btn = ctk.CTkButton(
            self.sidebar,
            text="FEE MANAGEMENT",
            font=BUTTON_FONT,
            fg_color=PRIMARY,
            text_color=BLACK,
            hover_color=SUCCESS,
            height=45,
            command=self.open_fees
        )
        self.fee_btn.pack(fill="x", padx=15, pady=10)

        self.attendance_btn = ctk.CTkButton(
            self.sidebar,
            text="ATTENDANCE PROTOCOL",
            font=BUTTON_FONT,
            fg_color=PRIMARY,
            text_color=BLACK,
            hover_color=SUCCESS,
            height=45,
            command=self.open_attendance
        )
        self.attendance_btn.pack(fill="x", padx=15, pady=10)

        self.logout_btn = ctk.CTkButton(
            self.sidebar,
            text="DISCONNECT",
            font=BUTTON_FONT,
            fg_color=DANGER,
            text_color=WHITE,
            height=45,
            command=self.logout
        )
        self.logout_btn.pack(side="bottom", fill="x", padx=15, pady=30)

    # =====================================================
    # HEADER
    # =====================================================
    def create_header(self):
        self.header = ctk.CTkFrame(
            self.root,
            fg_color=CARD,
            height=70,
            corner_radius=0
        )
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        ctk.CTkLabel(
            self.header,
            text="SYSTEM OVERVIEW",
            font=TITLE_FONT,
            text_color=PRIMARY
        ).pack(side="left", padx=20, pady=15)

        self.user_label = ctk.CTkLabel(
            self.header,
            text=f"Active User: {self.user.full_name}",
            font=NORMAL_FONT,
            text_color=TEXT_DIM
        )
        self.user_label.pack(side="right", padx=20)

    # =====================================================
    # STATISTICS CARDS
    # =====================================================
    def create_cards(self):
        self.card_frame = ctk.CTkFrame(self.root, fg_color=BACKGROUND)
        self.card_frame.pack(fill="x", padx=20, pady=20)

        # Configure columns to expand evenly
        self.card_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

        self.student_card = self.create_card("Total Active Students", "0", 0)
        self.fee_card = self.create_card("Total Revenue", "0", 1)
        self.pending_card = self.create_card("Pending Balances", "0", 2)
        self.records_card = self.create_card("Transactions Logged", "0", 3)

    def create_card(self, title, value, col):
        frame = ctk.CTkFrame(
            self.card_frame,
            fg_color=CARD,
            border_width=1,
            border_color=BORDER,
            corner_radius=10,
            height=120
        )
        frame.grid(row=0, column=col, padx=10, sticky="ew")
        frame.grid_propagate(False)

        # Center contents in the grid
        frame.grid_rowconfigure((0, 1), weight=1)
        frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            frame,
            text=title.upper(),
            text_color=TEXT_DIM,
            font=HEADER_FONT
        ).grid(row=0, column=0, pady=(15, 0))

        value_label = ctk.CTkLabel(
            frame,
            text=value,
            text_color=PRIMARY,
            font=(FONT, 28, "bold")
        )
        value_label.grid(row=1, column=0, pady=(0, 15))

        frame.value_label = value_label
        return frame
    
    # =====================================================
    # RECENT TABLES
    # =====================================================
    def create_recent_tables(self):
        self.bottom_frame = ctk.CTkFrame(self.root, fg_color=BACKGROUND)
        self.bottom_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # ================= LEFT TABLE =================
        left = ctk.CTkFrame(self.bottom_frame, fg_color=BACKGROUND)
        left.pack(side="left", fill="both", expand=True, padx=(0, 10))

        ctk.CTkLabel(
            left,
            text="RECENT REGISTRATIONS",
            font=HEADER_FONT,
            text_color=PRIMARY
        ).pack(anchor="w", pady=(0, 10))

        student_columns = ("Admission", "Name", "Class", "Phone")
        self.student_table = ttk.Treeview(
            left, columns=student_columns, show="headings", height=15
        )

        for c in student_columns:
            self.student_table.heading(c, text=c)
            self.student_table.column(c, width=120, anchor="center")

        self.student_table.pack(fill="both", expand=True)

        # ================= RIGHT TABLE =================
        right = ctk.CTkFrame(self.bottom_frame, fg_color=BACKGROUND)
        right.pack(side="right", fill="both", expand=True, padx=(10, 0))

        ctk.CTkLabel(
            right,
            text="RECENT TRANSACTIONS",
            font=HEADER_FONT,
            text_color=PRIMARY
        ).pack(anchor="w", pady=(0, 10))

        fee_columns = ("Receipt", "Student", "Amount")
        self.fee_table = ttk.Treeview(
            right, columns=fee_columns, show="headings", height=15
        )

        for c in fee_columns:
            self.fee_table.heading(c, text=c)
            self.fee_table.column(c, width=120, anchor="center")

        self.fee_table.pack(fill="both", expand=True)

    # =====================================================
    # LOAD DASHBOARD DATA
    # =====================================================
    def load_dashboard(self):
        data = dao.dashboard_data()

        # CustomTkinter uses .configure() instead of .config()
        self.student_card.value_label.configure(text=str(data["students"]))
        self.fee_card.value_label.configure(text=f"₹ {data['fee_collection']:,}")
        self.pending_card.value_label.configure(text=f"₹ {data['pending_fee']:,}")
        self.records_card.value_label.configure(text=str(data["fee_records"]))

        self.student_table.delete(*self.student_table.get_children())
        self.fee_table.delete(*self.fee_table.get_children())

        # Load Fees
        for fee in data["recent_fees"]:
            self.fee_table.insert(
                "", "end",
                values=(
                    fee.receipt_no,
                    fee.student.first_name + " " + fee.student.last_name,
                    f"₹ {fee.paid_amount}"
                )
            )

        # Load Students (Fixed array length to match 4 columns)
        for student in data["recent_students"]:
            self.student_table.insert(
                "", "end",
                values=(
                    student.admission_no,
                    f"{student.first_name} {student.last_name}",
                    student.class_name,
                    student.phone
                )
            )

    # =====================================================
    # WINDOW CONTROLS
    # =====================================================
    def open_students(self):
        StudentWindow(self.root)
        self.load_dashboard()

    def open_fees(self):
        FeeWindow(self.root)
        self.load_dashboard()
        
    def open_attendance(self):
        from gui.attendance import AttendanceWindow
        AttendanceWindow(self.root)

    def logout(self):
        answer = messagebox.askyesno(
            "Disconnect",
            "Terminate session and return to login screen?"
        )
        if not answer:
            return

        self.root.destroy()
        from gui.login import Login
        Login()

    def on_closing(self):
        """Ensures the entire Python process is killed when 'X' is clicked"""
        self.root.destroy()
        sys.exit(0)


# ==========================================================
# TEST
# ==========================================================
if __name__ == "__main__":
    from types import SimpleNamespace
    ctk.set_appearance_mode("dark")
    
    dummy = SimpleNamespace(full_name="Administrator")
    Dashboard(dummy)