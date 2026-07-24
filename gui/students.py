"""
==========================================================
Student Management System
Futuristic Student Management Window
==========================================================
"""

import os
import shutil
import customtkinter as ctk
from tkinter import filedialog
from tkinter import messagebox
from PIL import Image

from dao import dao
from config import *


class StudentWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Student Management")
        self.window.geometry("1500x850")
        self.window.configure(fg_color=BACKGROUND)
        self.window.minsize(1400, 800)
        self.window.grab_set()

        self.selected_student = None
        self.photo_path = ""
        self.photo_image = None
        
        # Dictionary to hold structured hierarchy data
        self.hierarchy_data = {}

        self.create_variables()
        self.create_layout()
        self.load_students()

    # =====================================================
    # VARIABLES (FIXED: Explicitly bound to self.window)
    # =====================================================
    def create_variables(self):
        self.admission_var = ctk.StringVar(master=self.window)
        self.roll_var = ctk.StringVar(master=self.window)
        self.first_name_var = ctk.StringVar(master=self.window)
        self.last_name_var = ctk.StringVar(master=self.window)
        self.gender_var = ctk.StringVar(master=self.window)
        self.dob_var = ctk.StringVar(master=self.window)
        self.class_var = ctk.StringVar(master=self.window)
        self.section_var = ctk.StringVar(master=self.window)
        self.father_var = ctk.StringVar(master=self.window)
        self.mother_var = ctk.StringVar(master=self.window)
        self.phone_var = ctk.StringVar(master=self.window)
        self.email_var = ctk.StringVar(master=self.window)
        self.city_var = ctk.StringVar(master=self.window)
        self.state_var = ctk.StringVar(master=self.window)
        self.pincode_var = ctk.StringVar(master=self.window)
        self.admission_date_var = ctk.StringVar(master=self.window)
        self.search_var = ctk.StringVar(master=self.window)

    # =====================================================
    # MAIN LAYOUT
    # =====================================================
    def create_layout(self):
        self.left_frame = ctk.CTkFrame(self.window, fg_color=CARD, width=430, corner_radius=0)
        self.left_frame.pack(side="left", fill="y")
        self.left_frame.pack_propagate(False)

        self.right_frame = ctk.CTkFrame(self.window, fg_color=BACKGROUND, corner_radius=0)
        self.right_frame.pack(side="right", fill="both", expand=True)

        self.create_form()
        self.create_table()

    # =====================================================
    # HELPER METHODS FOR FORM CREATION
    # =====================================================
    def create_entry(self, text, variable):
        ctk.CTkLabel(self.form_frame, text=text, text_color=TEXT, font=NORMAL_FONT).pack(anchor="w", pady=(6, 2))
        ctk.CTkEntry(
            self.form_frame, textvariable=variable, font=NORMAL_FONT,
            fg_color=SECONDARY, border_color=BORDER, border_width=1, text_color=TEXT
        ).pack(fill="x")

    def create_combobox(self, text, variable, values):
        ctk.CTkLabel(self.form_frame, text=text, text_color=TEXT, font=NORMAL_FONT).pack(anchor="w", pady=(6, 2))
        ctk.CTkComboBox(
            self.form_frame, variable=variable, values=values, state="readonly", font=NORMAL_FONT,
            fg_color=SECONDARY, border_color=BORDER, text_color=TEXT,
            dropdown_fg_color=CARD, dropdown_text_color=TEXT
        ).pack(fill="x")

    # =====================================================
    # CREATE FORM
    # =====================================================
    def create_form(self):
        ctk.CTkLabel(self.left_frame, text="Student Terminal", font=TITLE_FONT, text_color=PRIMARY).pack(pady=(20, 10))

        self.photo_label = ctk.CTkLabel(
            self.left_frame, text="[ NO DATA ]", width=150, height=180,
            fg_color=SECONDARY, text_color=TEXT_DIM, corner_radius=10
        )
        self.photo_label.pack(pady=5)

        ctk.CTkButton(
            self.left_frame, text="UPLOAD IMAGE", fg_color=PRIMARY, text_color=BLACK,
            hover_color=SUCCESS, font=BUTTON_FONT, cursor="hand2", command=self.choose_photo
        ).pack(pady=(5, 10))

        self.button_frame = ctk.CTkFrame(self.left_frame, fg_color=CARD)
        self.button_frame.pack(side="bottom", fill="x", padx=15, pady=15)

        ctk.CTkButton(self.button_frame, text="Add", fg_color=SUCCESS, text_color=BLACK, width=170, command=self.add_student).grid(row=0, column=0, padx=5, pady=5)
        ctk.CTkButton(self.button_frame, text="Update", fg_color=PRIMARY, text_color=BLACK, width=170, command=self.update_student).grid(row=0, column=1, padx=5, pady=5)
        ctk.CTkButton(self.button_frame, text="Delete", fg_color=DANGER, text_color=WHITE, width=170, command=self.delete_student).grid(row=1, column=0, padx=5, pady=5)
        ctk.CTkButton(self.button_frame, text="Clear", fg_color=WARNING, text_color=BLACK, width=170, command=self.clear_form).grid(row=1, column=1, padx=5, pady=5)
        ctk.CTkButton(self.button_frame, text="Refresh DB", fg_color="#009688", text_color=WHITE, command=self.refresh).grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

        self.form_frame = ctk.CTkScrollableFrame(self.left_frame, fg_color=CARD, corner_radius=0)
        self.form_frame.pack(side="top", fill="both", expand=True, padx=10, pady=5)

        self.create_entry("Admission No", self.admission_var)
        self.create_entry("Roll No", self.roll_var)
        self.create_entry("First Name", self.first_name_var)
        self.create_entry("Last Name", self.last_name_var)
        self.create_combobox("Gender", self.gender_var, ["Male", "Female", "Other"])
        self.create_entry("Date of Birth (YYYY-MM-DD)", self.dob_var)
        self.create_entry("Class", self.class_var)
        self.create_entry("Section", self.section_var)
        self.create_entry("Father Name", self.father_var)
        self.create_entry("Mother Name", self.mother_var)
        self.create_entry("Phone Number", self.phone_var)
        self.create_entry("Email", self.email_var)
        self.create_entry("City", self.city_var)
        self.create_entry("State", self.state_var)
        self.create_entry("Pincode", self.pincode_var)
        self.create_entry("Admission Date (YYYY-MM-DD)", self.admission_date_var)

        ctk.CTkLabel(self.form_frame, text="Address", text_color=TEXT, font=NORMAL_FONT).pack(anchor="w", pady=(8, 2))
        self.address_text = ctk.CTkTextbox(
            self.form_frame, height=80, font=NORMAL_FONT,
            fg_color=SECONDARY, border_color=BORDER, border_width=1, text_color=TEXT
        )
        self.address_text.pack(fill="x")

    # =====================================================
    # CREATE VIEWS & TABS (MODERN & FUTURISTIC)
    # =====================================================
    def create_table(self):
        self.tabview = ctk.CTkTabview(self.right_frame, fg_color=BACKGROUND)
        self.tabview.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.tab_master = self.tabview.add("All Students (Master)")
        self.tab_hier = self.tabview.add("By Class & Section")

        # ==========================================
        # TAB 1: MODERN MASTER VIEW (All Students Grid)
        # ==========================================
        master_top_frame = ctk.CTkFrame(self.tab_master, fg_color=BACKGROUND, height=50)
        master_top_frame.pack(fill="x", pady=(0, 10))
        master_top_frame.pack_propagate(False)

        ctk.CTkEntry(
            master_top_frame, textvariable=self.search_var, placeholder_text="Query Student Database by keyword...",
            font=NORMAL_FONT, fg_color=SECONDARY, border_color=BORDER, text_color=TEXT, height=35
        ).pack(side="left", fill="x", expand=True, padx=(0, 10))

        ctk.CTkButton(
            master_top_frame, text="Execute Search", fg_color=PRIMARY, text_color=BLACK, 
            height=35, font=BUTTON_FONT, hover_color=SUCCESS, command=self.search_student
        ).pack(side="left", padx=5)

        self.master_content = ctk.CTkScrollableFrame(self.tab_master, fg_color=CARD, corner_radius=10)
        self.master_content.pack(fill="both", expand=True)

        # ==========================================
        # TAB 2: HIERARCHY VIEW (Class -> Section -> Student)
        # ==========================================
        self.hier_header_frame = ctk.CTkFrame(self.tab_hier, fg_color=BACKGROUND, height=50)
        self.hier_header_frame.pack(fill="x", pady=(0, 10))
        self.hier_header_frame.pack_propagate(False)

        self.hier_back_btn = ctk.CTkButton(
            self.hier_header_frame, text="⬅ Back", width=80, 
            fg_color=SECONDARY, hover_color=PRIMARY, text_color=TEXT, font=BUTTON_FONT
        )
        
        self.hier_title = ctk.CTkLabel(self.hier_header_frame, text="System Directory", font=TITLE_FONT, text_color=PRIMARY)
        self.hier_title.pack(side="left", padx=10)

        self.hier_content = ctk.CTkScrollableFrame(self.tab_hier, fg_color=CARD, corner_radius=10)
        self.hier_content.pack(fill="both", expand=True)

    # =====================================================
    # LOGIC: DATA LOADING & RENDERING
    # =====================================================
    def load_students(self):
        self.hierarchy_data = {}
        all_students = dao.get_all_students()

        for student in all_students:
            c_name = student.class_name if student.class_name else "Unassigned"
            s_name = student.section if student.section else "Unassigned"
            
            if c_name not in self.hierarchy_data:
                self.hierarchy_data[c_name] = {}
            if s_name not in self.hierarchy_data[c_name]:
                self.hierarchy_data[c_name][s_name] = []
                
            self.hierarchy_data[c_name][s_name].append(student)

        self.render_master_grid(all_students)
        self.render_classes_view()

    def render_master_grid(self, students_list):
        for widget in self.master_content.winfo_children():
            widget.destroy()

        if not students_list:
            ctk.CTkLabel(self.master_content, text="No student records found.", font=TITLE_FONT, text_color=TEXT_DIM).pack(pady=40)
            return

        for student in students_list:
            card = ctk.CTkFrame(self.master_content, fg_color=SECONDARY, corner_radius=8, height=60)
            card.pack(fill="x", pady=6, padx=15)
            card.pack_propagate(False)
            
            info = f"👤  [{student.admission_no}] {student.first_name} {student.last_name}   |   Class: {student.class_name} - {student.section}   |   Roll: {student.roll_no}"
            ctk.CTkLabel(card, text=info, font=("Segoe UI", 14, "bold"), text_color=TEXT).pack(side="left", padx=20)
            
            ctk.CTkButton(
                card, text="LOAD TERMINAL", width=120, height=32,
                fg_color=PRIMARY, hover_color=SUCCESS, text_color=BLACK, font=BUTTON_FONT,
                command=lambda s=student: self.populate_form(s)
            ).pack(side="right", padx=20)

    def render_classes_view(self):
        for widget in self.hier_content.winfo_children():
            widget.destroy()
            
        self.hier_back_btn.pack_forget() 
        self.hier_title.configure(text="Class Directory")
        
        for c_name, sections_dict in sorted(self.hierarchy_data.items()):
            num_sections = len(sections_dict)
            
            btn = ctk.CTkButton(
                self.hier_content, 
                text=f"📂  Class {c_name}    —    {num_sections} Section(s) inside", 
                font=("Segoe UI", 16, "bold"),
                fg_color=SECONDARY, hover_color=PRIMARY, text_color=TEXT,
                height=60, corner_radius=8, anchor="w",
                command=lambda c=c_name: self.render_sections_view(c)
            )
            btn.pack(fill="x", pady=8, padx=15)

    def render_sections_view(self, c_name):
        for widget in self.hier_content.winfo_children():
            widget.destroy()
            
        self.hier_back_btn.pack(side="left", padx=(10, 0))
        self.hier_back_btn.configure(command=self.render_classes_view)
        self.hier_title.configure(text=f"Class {c_name} > Sections")
        
        for s_name, students_list in sorted(self.hierarchy_data[c_name].items()):
            num_students = len(students_list)
            
            btn = ctk.CTkButton(
                self.hier_content, 
                text=f"📁  Section {s_name}    —    {num_students} Student(s) enrolled", 
                font=("Segoe UI", 16, "bold"),
                fg_color=SECONDARY, hover_color=PRIMARY, text_color=TEXT,
                height=60, corner_radius=8, anchor="w",
                command=lambda c=c_name, s=s_name: self.render_students_view(c, s)
            )
            btn.pack(fill="x", pady=8, padx=15)

    def render_students_view(self, c_name, s_name):
        for widget in self.hier_content.winfo_children():
            widget.destroy()
            
        self.hier_back_btn.configure(command=lambda: self.render_sections_view(c_name))
        self.hier_title.configure(text=f"Class {c_name} > Section {s_name} > Students")
        
        students_list = sorted(self.hierarchy_data[c_name][s_name], key=lambda x: x.first_name)
        
        for student in students_list:
            card = ctk.CTkFrame(self.hier_content, fg_color=SECONDARY, corner_radius=8, height=50)
            card.pack(fill="x", pady=5, padx=15)
            card.pack_propagate(False)
            
            info = f"👤 [{student.roll_no}]  {student.first_name} {student.last_name}"
            ctk.CTkLabel(card, text=info, font=("Segoe UI", 15, "bold"), text_color=TEXT).pack(side="left", padx=20)
            
            ctk.CTkButton(
                card, text="LOAD TERMINAL", width=120, height=30,
                fg_color=PRIMARY, hover_color=SUCCESS, text_color=BLACK, font=BUTTON_FONT,
                command=lambda s=student: self.populate_form(s)
            ).pack(side="right", padx=20)

    # =====================================================
    # FORM POPULATION & SEARCH (BULLET-PROOFED)
    # =====================================================
    def populate_form(self, student):
        try:
            self.selected_student = student.id
            self.admission_var.set(str(student.admission_no or ""))
            self.roll_var.set(str(student.roll_no or ""))
            self.first_name_var.set(str(student.first_name or ""))
            self.last_name_var.set(str(student.last_name or ""))
            self.gender_var.set(str(student.gender or ""))
            self.dob_var.set(str(student.dob or ""))
            self.class_var.set(str(student.class_name or ""))
            self.section_var.set(str(student.section or ""))
            self.father_var.set(str(student.father_name or ""))
            self.mother_var.set(str(student.mother_name or ""))
            self.phone_var.set(str(student.phone or ""))
            self.email_var.set(str(student.email or ""))
            self.city_var.set(str(student.city or ""))
            self.state_var.set(str(student.state or ""))
            self.pincode_var.set(str(student.pincode or ""))
            self.admission_date_var.set(str(student.admission_date or ""))

            self.address_text.delete("1.0", ctk.END)
            self.address_text.insert(ctk.END, str(student.address or ""))

            self.photo_path = student.photo if student.photo else ""
            if self.photo_path and os.path.exists(self.photo_path):
                try:
                    img = Image.open(self.photo_path)
                    self.photo_image = ctk.CTkImage(light_image=img, dark_image=img, size=(150, 180))
                    self.photo_label.configure(image=self.photo_image, text="")
                except Exception:
                    self.photo_label.configure(image=None, text="[ ERROR ]")
            else:
                self.photo_label.configure(image=None, text="[ NO DATA ]")
                
        except Exception as err:
            messagebox.showerror("Terminal Error", f"Could not load data into terminal:\n{str(err)}")

    # =====================================================
    # CRUD OPERATIONS
    # =====================================================
    def choose_photo(self):
        file = filedialog.askopenfilename(title="Select Photo", filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
        if file:
            self.photo_path = file
            img = Image.open(file)
            self.photo_image = ctk.CTkImage(light_image=img, dark_image=img, size=(150, 180))
            self.photo_label.configure(image=self.photo_image, text="")

    def add_student(self):
        if not self.first_name_var.get().strip():
            messagebox.showerror("Error", "First Name is required.")
            return

        if not self.admission_var.get().strip(): self.admission_var.set(dao.generate_admission_no())
        if not self.roll_var.get().strip(): self.roll_var.set(dao.generate_roll_no())

        photo = self.photo_path
        if self.photo_path:
            dest = os.path.join(PHOTOS_DIR, os.path.basename(self.photo_path))
            try:
                shutil.copy(self.photo_path, dest)
                photo = dest
            except: pass

        status = dao.add_student(
            self.admission_var.get(), self.roll_var.get(), self.first_name_var.get(), self.last_name_var.get(),
            self.gender_var.get(), self.dob_var.get(), self.class_var.get(), self.section_var.get(),
            self.father_var.get(), self.mother_var.get(), self.phone_var.get(), self.email_var.get(),
            self.address_text.get("1.0", ctk.END).strip(), self.city_var.get(), self.state_var.get(),
            self.pincode_var.get(), photo, self.admission_date_var.get()
        )

        if status:
            messagebox.showinfo("Success", "Student Added Successfully.")
            self.refresh()
        else: messagebox.showerror("Error", "Unable to Add Student.")

    def update_student(self):
        if not self.selected_student:
            messagebox.showwarning("Warning", "Please select a student first.")
            return

        photo = self.photo_path
        if self.photo_path and os.path.exists(self.photo_path):
            dest = os.path.join(PHOTOS_DIR, os.path.basename(self.photo_path))
            try:
                shutil.copy(self.photo_path, dest)
                photo = dest
            except: pass

        status = dao.update_student(
            self.selected_student, self.admission_var.get(), self.roll_var.get(), self.first_name_var.get(),
            self.last_name_var.get(), self.gender_var.get(), self.dob_var.get(), self.class_var.get(),
            self.section_var.get(), self.father_var.get(), self.mother_var.get(), self.phone_var.get(),
            self.email_var.get(), self.address_text.get("1.0", ctk.END).strip(), self.city_var.get(),
            self.state_var.get(), self.pincode_var.get(), photo, self.admission_date_var.get()
        )

        if status:
            messagebox.showinfo("Success", "Student Updated Successfully.")
            self.refresh()
        else: messagebox.showerror("Error", "Unable to Update Student.")

    def delete_student(self):
        if not self.selected_student:
            messagebox.showwarning("Warning", "Please select a student first.")
            return
        if messagebox.askyesno("Confirm", "Purge student record?"):
            if dao.delete_student(self.selected_student):
                messagebox.showinfo("Success", "Student Record Purged.")
                self.refresh()
            else: messagebox.showerror("Error", "Unable to Delete Student.")

    def search_student(self):
        keyword = self.search_var.get().strip()
        students = dao.get_all_students() if not keyword else dao.search_students(keyword)
        self.render_master_grid(students)

    def clear_form(self):
        self.selected_student = None
        self.photo_path = ""
        for var in [self.admission_var, self.roll_var, self.first_name_var, self.last_name_var, self.gender_var, 
                    self.dob_var, self.class_var, self.section_var, self.father_var, self.mother_var, self.phone_var, 
                    self.email_var, self.city_var, self.state_var, self.pincode_var, self.admission_date_var]:
            var.set("")
        self.address_text.delete("1.0", ctk.END)
        self.photo_label.configure(image=None, text="[ NO DATA ]")

    def refresh(self):
        self.clear_form()
        self.load_students()

    def close(self):
        self.window.destroy()

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    root = ctk.CTk()
    root.withdraw()
    StudentWindow(root)
    root.mainloop()