"""
==========================================================
Student Management System
Futuristic Attendance Window - Class Dashboard Edition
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
        self.window.title("Attendance Dashboard")
        self.window.geometry("1200x750")
        self.window.configure(fg_color=BACKGROUND)
        self.window.grab_set()

        self.student_vars = {} 
        self.class_groups = {} # Stores the grouped data in memory
        self.current_date = ""

        self.create_variables()
        self.create_layout()

    def create_variables(self):
        self.date_var = ctk.StringVar(value=date.today().strftime("%Y-%m-%d"))

    def create_layout(self):
        # TOP FRAME: Date Selection
        self.top_frame = ctk.CTkFrame(self.window, fg_color=CARD, height=70, corner_radius=0)
        self.top_frame.pack(side="top", fill="x")
        self.top_frame.pack_propagate(False)

        ctk.CTkLabel(self.top_frame, text="TARGET DATE (YYYY-MM-DD):", text_color=TEXT_DIM, font=BUTTON_FONT).pack(side="left", padx=(20, 5), pady=20)
        ctk.CTkEntry(self.top_frame, textvariable=self.date_var, width=150, fg_color=SECONDARY, border_color=BORDER, text_color=TEXT).pack(side="left", padx=5, pady=20)

        ctk.CTkButton(self.top_frame, text="LOAD DASHBOARD", fg_color=PRIMARY, text_color=BLACK, font=BUTTON_FONT, hover_color=SUCCESS, command=self.load_dashboard).pack(side="left", padx=20, pady=20)

        # BODY FRAME: Holds the Sidebar and Main Roster
        self.body_frame = ctk.CTkFrame(self.window, fg_color=BACKGROUND)
        self.body_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # LEFT SIDEBAR: Class Summary
        self.sidebar_frame = ctk.CTkScrollableFrame(self.body_frame, fg_color=CARD, width=250, corner_radius=10)
        self.sidebar_frame.pack(side="left", fill="y", padx=(0, 10))
        
        ctk.CTkLabel(self.sidebar_frame, text="CLASS SUMMARY", font=TITLE_FONT, text_color=PRIMARY).pack(pady=(10, 20))

        # RIGHT PANEL: Roster and Action Buttons
        self.right_panel = ctk.CTkFrame(self.body_frame, fg_color=BACKGROUND)
        self.right_panel.pack(side="right", fill="both", expand=True)

        self.roster_frame = ctk.CTkScrollableFrame(self.right_panel, fg_color=BACKGROUND, corner_radius=10)
        self.roster_frame.pack(fill="both", expand=True, pady=(0, 10))

        self.bottom_frame = ctk.CTkFrame(self.right_panel, fg_color=CARD, height=70, corner_radius=10)
        self.bottom_frame.pack(side="bottom", fill="x")
        self.bottom_frame.pack_propagate(False)

        ctk.CTkButton(self.bottom_frame, text="MARK ALL PRESENT", fg_color=SECONDARY, text_color=TEXT, font=BUTTON_FONT, command=self.mark_all_present).pack(side="left", padx=20, pady=15)
        ctk.CTkButton(self.bottom_frame, text="SAVE CLASS LOG", fg_color=SUCCESS, text_color=BLACK, font=BUTTON_FONT, command=self.save_attendance).pack(side="right", padx=20, pady=15)

    def load_dashboard(self):
        # Clear existing sidebar buttons and roster
        for widget in self.sidebar_frame.winfo_children():
            if isinstance(widget, ctk.CTkButton):
                widget.destroy()
        
        for widget in self.roster_frame.winfo_children():
            widget.destroy()
            
        self.student_vars.clear()
        self.class_groups.clear()

        self.current_date = self.date_var.get().strip()
        if not self.current_date:
            messagebox.showwarning("Warning", "Please provide a target date.")
            return

        try:
            # Fetch everyone at once in the background
            full_roster = dao.get_class_roster_with_attendance("", "", self.current_date)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error querying database: {e}")
            return

        if not full_roster:
            ctk.CTkLabel(self.sidebar_frame, text="No students found.", font=NORMAL_FONT, text_color=TEXT_DIM).pack(pady=20)
            return

        # Process data to group by Class
        for item in full_roster:
            c_name = item["student"].class_name
            if not c_name:
                c_name = "Unassigned"
                
            if c_name not in self.class_groups:
                self.class_groups[c_name] = {"total": 0, "present": 0, "students": []}
            
            self.class_groups[c_name]["total"] += 1
            if item["status"] == "Present":
                self.class_groups[c_name]["present"] += 1
                
            self.class_groups[c_name]["students"].append(item)

        # Generate Class Buttons in the Sidebar
        for c_name, data in sorted(self.class_groups.items()):
            btn_text = f"Class {c_name}\n({data['present']}/{data['total']} Present)"
            
            # Create a button for each class that passes the class name to the load_class function
            btn = ctk.CTkButton(
                self.sidebar_frame, 
                text=btn_text, 
                fg_color=SECONDARY, 
                text_color=TEXT, 
                hover_color=PRIMARY,
                height=50,
                command=lambda c=c_name: self.load_specific_class(c)
            )
            btn.pack(fill="x", pady=5, padx=10)

    def load_specific_class(self, class_name):
        # Clear existing rows in the roster frame
        for widget in self.roster_frame.winfo_children():
            widget.destroy()
        self.student_vars.clear()

        class_data = self.class_groups.get(class_name, {})
        students = class_data.get("students", [])

        # Build Headers
        header_row = ctk.CTkFrame(self.roster_frame, fg_color=PRIMARY_DARK, height=40, corner_radius=5)
        header_row.pack(fill="x", pady=(0, 10))
        header_row.pack_propagate(False)
        
        ctk.CTkLabel(header_row, text="ROLL NO", font=BUTTON_FONT, text_color=WHITE, width=80).pack(side="left", padx=10)
        ctk.CTkLabel(header_row, text="SECTION", font=BUTTON_FONT, text_color=WHITE, width=80).pack(side="left", padx=10)
        ctk.CTkLabel(header_row, text="STUDENT NAME", font=BUTTON_FONT, text_color=WHITE, width=200, anchor="w").pack(side="left", padx=10)
        ctk.CTkLabel(header_row, text="STATUS", font=BUTTON_FONT, text_color=WHITE, width=120).pack(side="left", padx=10)
        ctk.CTkLabel(header_row, text="REMARKS", font=BUTTON_FONT, text_color=WHITE, anchor="w").pack(side="left", fill="x", expand=True, padx=10)

        # Build Rows for this specific class
        for item in students:
            student = item["student"]
            
            row = ctk.CTkFrame(self.roster_frame, fg_color=SECONDARY, height=50, corner_radius=5)
            row.pack(fill="x", pady=3)
            row.pack_propagate(False)

            ctk.CTkLabel(row, text=student.roll_no, font=NORMAL_FONT, text_color=TEXT, width=80).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=student.section, font=NORMAL_FONT, text_color=TEXT_DIM, width=80).pack(side="left", padx=10)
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
        # Because we only loaded one class, this will run fast without lagging!
        for data in self.student_vars.values():
            data["status_var"].set("Present")

    def save_attendance(self):
        if not self.student_vars:
            messagebox.showwarning("Warning", "No class roster currently loaded to save.")
            return

        success = True
        for student_id, data in self.student_vars.items():
            status = data["status_var"].get()
            remarks = data["remarks_var"].get().strip()
            
            if not dao.mark_attendance(student_id, self.current_date, status, remarks):
                success = False

        if success:
            messagebox.showinfo("Success", f"Attendance for this class logged successfully.")
            # Reload the dashboard to update the Present counts in the sidebar
            self.load_dashboard()
        else:
            messagebox.showerror("Error", "There was an issue saving some records.")

# Execution block for testing this window standalone
if __name__ == "__main__":
    app = ctk.CTk()
    app.title("Main App Background")
    app.geometry("400x300")
    
    attendance_ui = AttendanceWindow(app)
    
    app.mainloop()