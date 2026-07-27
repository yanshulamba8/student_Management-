"""
==========================================================
Student Management System
Futuristic Attendance Window
==========================================================
"""

import customtkinter as ctk
from tkinter import messagebox
from datetime import date

from dao import dao
from config import *

class AttendanceWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Attendance Roster")
        self.window.geometry("1100x700")
        self.window.configure(fg_color=BACKGROUND)
        self.window.grab_set()

        self.student_vars = {} # Stores variables for bulk saving

        self.create_variables()
        self.create_layout()

    def create_variables(self):
        self.date_var = ctk.StringVar(value=date.today().strftime("%Y-%m-%d"))
        self.class_var = ctk.StringVar(value="10")
        self.section_var = ctk.StringVar(value="A")

    def create_layout(self):
        # TOP FRAME: Filters
        self.top_frame = ctk.CTkFrame(self.window, fg_color=CARD, height=80, corner_radius=0)
        self.top_frame.pack(side="top", fill="x")
        self.top_frame.pack_propagate(False)

        ctk.CTkLabel(self.top_frame, text="TARGET DATE (YYYY-MM-DD):", text_color=TEXT_DIM, font=BUTTON_FONT).pack(side="left", padx=(20, 5))
        ctk.CTkEntry(self.top_frame, textvariable=self.date_var, width=120, fg_color=SECONDARY, border_color=BORDER, text_color=TEXT).pack(side="left", padx=5)

        ctk.CTkLabel(self.top_frame, text="CLASS:", text_color=TEXT_DIM, font=BUTTON_FONT).pack(side="left", padx=(20, 5))
        ctk.CTkEntry(self.top_frame, textvariable=self.class_var, width=60, fg_color=SECONDARY, border_color=BORDER, text_color=TEXT).pack(side="left", padx=5)

        ctk.CTkLabel(self.top_frame, text="SECTION:", text_color=TEXT_DIM, font=BUTTON_FONT).pack(side="left", padx=(20, 5))
        ctk.CTkEntry(self.top_frame, textvariable=self.section_var, width=60, fg_color=SECONDARY, border_color=BORDER, text_color=TEXT).pack(side="left", padx=5)

        ctk.CTkButton(self.top_frame, text="LOAD ROSTER", fg_color=PRIMARY, text_color=BLACK, font=BUTTON_FONT, hover_color=SUCCESS, command=self.load_roster).pack(side="right", padx=20)

        # MIDDLE FRAME: Roster Grid
        self.roster_frame = ctk.CTkScrollableFrame(self.window, fg_color=BACKGROUND)
        self.roster_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # BOTTOM FRAME: Action Buttons
        self.bottom_frame = ctk.CTkFrame(self.window, fg_color=CARD, height=60, corner_radius=0)
        self.bottom_frame.pack(side="bottom", fill="x")
        self.bottom_frame.pack_propagate(False)

        ctk.CTkButton(self.bottom_frame, text="MARK ALL PRESENT", fg_color=SECONDARY, text_color=TEXT, font=BUTTON_FONT, command=self.mark_all_present).pack(side="left", padx=20, pady=15)
        ctk.CTkButton(self.bottom_frame, text="SAVE ATTENDANCE LOG", fg_color=SUCCESS, text_color=BLACK, font=BUTTON_FONT, command=self.save_attendance).pack(side="right", padx=20, pady=15)

    def load_roster(self):
        # Clear existing rows
        for widget in self.roster_frame.winfo_children():
            widget.destroy()
        self.student_vars.clear()

        c_name = self.class_var.get().strip()
        s_name = self.section_var.get().strip()
        t_date = self.date_var.get().strip()

        if not c_name or not s_name or not t_date:
            messagebox.showwarning("Warning", "Please fill all filter fields.")
            return

        try:
            roster = dao.get_class_roster_with_attendance(c_name, s_name, t_date)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error querying database: {e}")
            return

        if not roster:
            ctk.CTkLabel(self.roster_frame, text="No students found for this Class and Section.", font=TITLE_FONT, text_color=TEXT_DIM).pack(pady=40)
            return

        # Headers
        header_row = ctk.CTkFrame(self.roster_frame, fg_color=PRIMARY_DARK, height=40, corner_radius=5)
        header_row.pack(fill="x", pady=(0, 10))
        header_row.pack_propagate(False)
        
        ctk.CTkLabel(header_row, text="ROLL NO", font=BUTTON_FONT, text_color=WHITE, width=80).pack(side="left", padx=10)
        ctk.CTkLabel(header_row, text="STUDENT NAME", font=BUTTON_FONT, text_color=WHITE, width=200, anchor="w").pack(side="left", padx=10)
        ctk.CTkLabel(header_row, text="STATUS", font=BUTTON_FONT, text_color=WHITE, width=120).pack(side="left", padx=10)
        ctk.CTkLabel(header_row, text="REMARKS", font=BUTTON_FONT, text_color=WHITE, anchor="w").pack(side="left", fill="x", expand=True, padx=10)

        # Build rows
        for item in roster:
            student = item["student"]
            
            row = ctk.CTkFrame(self.roster_frame, fg_color=SECONDARY, height=50, corner_radius=5)
            row.pack(fill="x", pady=3)
            row.pack_propagate(False)

            ctk.CTkLabel(row, text=student.roll_no, font=NORMAL_FONT, text_color=TEXT, width=80).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=f"{student.first_name} {student.last_name}", font=NORMAL_FONT, text_color=PRIMARY, width=200, anchor="w").pack(side="left", padx=10)

            status_var = ctk.StringVar(value=item["status"])
            status_combo = ctk.CTkComboBox(row, variable=status_var, values=["Present", "Absent", "Leave", "Half-Day"], width=120, state="readonly", fg_color=CARD, border_color=BORDER, text_color=TEXT)
            status_combo.pack(side="left", padx=10)

            remarks_var = ctk.StringVar(value=item["remarks"])
            remarks_entry = ctk.CTkEntry(row, textvariable=remarks_var, fg_color=CARD, border_color=BORDER, text_color=TEXT)
            remarks_entry.pack(side="left", fill="x", expand=True, padx=10)

            # Store references to save later
            self.student_vars[student.id] = {
                "status_var": status_var,
                "remarks_var": remarks_var
            }

    def mark_all_present(self):
        for data in self.student_vars.values():
            data["status_var"].set("Present")

    def save_attendance(self):
        t_date = self.date_var.get().strip()
        if not self.student_vars:
            messagebox.showwarning("Warning", "No roster loaded to save.")
            return

        success = True
        for student_id, data in self.student_vars.items():
            status = data["status_var"].get()
            remarks = data["remarks_var"].get().strip()
            
            if not dao.mark_attendance(student_id, t_date, status, remarks):
                success = False

        if success:
            messagebox.showinfo("Success", f"Attendance roster for {t_date} successfully logged to mainframe.")
        else:
            messagebox.showerror("Error", "There was an issue saving some records. Check database connection.")