"""
==========================================================
Student Management System
Futuristic Student-Centric Fee Management Window
==========================================================
"""

import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

from dao import dao
from config import *


class FeeWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Fee Management Terminal")
        self.window.geometry("1450x800")
        self.window.configure(fg_color=BACKGROUND)
        self.window.grab_set()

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

        self.selected_student_id = None
        self.selected_fee_id = None
        
        self.create_variables()
        self.create_layout()
        self.load_students_ledger()

    # =====================================================
    # VARIABLES (FIXED: Explicitly bound to self.window)
    # =====================================================
    def create_variables(self):
        self.search_student_var = ctk.StringVar(master=self.window)
        
        self.receipt_var = ctk.StringVar(master=self.window)
        self.fee_type_var = ctk.StringVar(master=self.window)
        self.amount_var = ctk.StringVar(master=self.window)
        self.discount_var = ctk.StringVar(master=self.window, value="0")
        self.paid_var = ctk.StringVar(master=self.window)
        self.balance_var = ctk.StringVar(master=self.window)
        self.mode_var = ctk.StringVar(master=self.window)
        self.status_var = ctk.StringVar(master=self.window, value="Paid")
        self.date_var = ctk.StringVar(master=self.window)

    # =====================================================
    # MAIN LAYOUT
    # =====================================================
    def create_layout(self):
        # LEFT PANEL: STUDENT LEDGER
        self.left = ctk.CTkFrame(self.window, fg_color=CARD, width=400, corner_radius=0)
        self.left.pack(side="left", fill="y")
        self.left.pack_propagate(False)

        # RIGHT PANEL: FEE DATA & TERMINAL
        self.right = ctk.CTkFrame(self.window, fg_color=BACKGROUND, corner_radius=0)
        self.right.pack(side="right", fill="both", expand=True)

        self.build_left_panel()
        self.build_right_panel()

    # =====================================================
    # LEFT PANEL: STUDENT SEARCH & LIST
    # =====================================================
    def build_left_panel(self):
        ctk.CTkLabel(self.left, text="STUDENT LEDGER", font=TITLE_FONT, text_color=PRIMARY).pack(pady=(20, 10))

        search_frame = ctk.CTkFrame(self.left, fg_color=CARD)
        search_frame.pack(fill="x", padx=15, pady=10)
        
        ctk.CTkEntry(
            search_frame, textvariable=self.search_student_var, placeholder_text="Search Student...",
            fg_color=SECONDARY, border_color=BORDER, text_color=TEXT, height=35
        ).pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        ctk.CTkButton(
            search_frame, text="FIND", width=60, height=35, fg_color=PRIMARY, text_color=BLACK, 
            hover_color=SUCCESS, font=BUTTON_FONT, command=self.load_students_ledger
        ).pack(side="right")

        self.student_list_frame = ctk.CTkScrollableFrame(self.left, fg_color=BACKGROUND, corner_radius=10)
        self.student_list_frame.pack(fill="both", expand=True, padx=15, pady=10)

    # =====================================================
    # RIGHT PANEL: TABS FOR RECORDS & TRANSACTION FORM
    # =====================================================
    def build_right_panel(self):
        # Header displaying the actively selected student
        self.header_frame = ctk.CTkFrame(self.right, fg_color=SECONDARY, height=80, corner_radius=0)
        self.header_frame.pack(fill="x")
        self.header_frame.pack_propagate(False)
        
        self.active_student_label = ctk.CTkLabel(
            self.header_frame, text="AWAITING STUDENT SELECTION...", 
            font=("Consolas", 20, "bold"), text_color=TEXT_DIM
        )
        self.active_student_label.pack(side="left", padx=25, pady=25)

        self.tabview = ctk.CTkTabview(self.right, fg_color=BACKGROUND)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        self.tab_records = self.tabview.add("Student Fee Records")
        self.tab_form = self.tabview.add("Process Transaction")

        self.build_records_tab()
        self.build_form_tab()

    def build_records_tab(self):
        # Totals Dashboard
        self.totals_frame = ctk.CTkFrame(self.tab_records, fg_color=CARD, height=60, corner_radius=10)
        self.totals_frame.pack(fill="x", pady=(0, 15))
        self.totals_frame.pack_propagate(False)

        self.total_paid_label = ctk.CTkLabel(self.totals_frame, text="TOTAL PAID: ₹ 0", font=HEADER_FONT, text_color=SUCCESS)
        self.total_paid_label.pack(side="left", padx=30, pady=15)
        
        self.total_pending_label = ctk.CTkLabel(self.totals_frame, text="TOTAL PENDING: ₹ 0", font=HEADER_FONT, text_color=DANGER)
        self.total_pending_label.pack(side="right", padx=30, pady=15)

        # Treeview (Fee list)
        columns = ("ID", "Receipt No", "Fee Type", "Amount", "Discount", "Paid", "Balance", "Status", "Date")
        self.table = ttk.Treeview(self.tab_records, columns=columns, show="headings")

        # Column Formatting
        self.table.heading("ID", text="ID")
        self.table.column("ID", width=40, anchor="center")
        
        for col in columns[1:]:
            self.table.heading(col, text=col)
            self.table.column(col, width=110, anchor="center")

        scrollbar = ttk.Scrollbar(self.tab_records, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.table.bind("<Double-1>", self.select_fee_record)

    def build_form_tab(self):
        form_container = ctk.CTkFrame(self.tab_form, fg_color=CARD, corner_radius=10)
        form_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Use a grid layout to organize inputs cleanly
        form_container.grid_columnconfigure((0, 1), weight=1, pad=30)
        
        # Left Column Inputs
        self.create_entry(form_container, "Receipt No", self.receipt_var, 0, 0)
        self.create_entry(form_container, "Amount", self.amount_var, 1, 0)
        self.create_entry(form_container, "Paid Amount", self.paid_var, 2, 0)
        self.create_combobox(form_container, "Payment Mode", self.mode_var, ["Cash", "UPI", "Card", "Bank Transfer", "Cheque"], 3, 0)
        self.create_entry(form_container, "Payment Date (YYYY-MM-DD)", self.date_var, 4, 0)

        # Right Column Inputs
        self.create_combobox(form_container, "Fee Type", self.fee_type_var, ["Tuition", "Transport", "Exam", "Library", "Hostel", "Annual Fee", "Sports & Games"], 0, 1)
        self.create_entry(form_container, "Discount", self.discount_var, 1, 1)
        self.create_entry(form_container, "Balance", self.balance_var, 2, 1)
        self.create_combobox(form_container, "Payment Status", self.status_var, ["Paid", "Partial", "Pending"], 3, 1)

        # Remarks (Spans both columns)
        ctk.CTkLabel(form_container, text="Remarks", text_color=TEXT, font=NORMAL_FONT).grid(row=5, column=0, columnspan=2, sticky="sw", padx=20, pady=(15, 2))
        self.remarks_text = ctk.CTkTextbox(
            form_container, height=60, font=NORMAL_FONT, fg_color=SECONDARY, 
            border_color=BORDER, border_width=1, text_color=TEXT
        )
        self.remarks_text.grid(row=6, column=0, columnspan=2, sticky="ew", padx=20)

        # Buttons Frame
        btn_frame = ctk.CTkFrame(form_container, fg_color=CARD)
        btn_frame.grid(row=7, column=0, columnspan=2, pady=30)

        ctk.CTkButton(btn_frame, text="Collect Fee", fg_color=SUCCESS, text_color=BLACK, font=BUTTON_FONT, width=150, command=self.collect_fee).grid(row=0, column=0, padx=10)
        ctk.CTkButton(btn_frame, text="Update Record", fg_color=PRIMARY, text_color=BLACK, font=BUTTON_FONT, width=150, command=self.update_fee).grid(row=0, column=1, padx=10)
        ctk.CTkButton(btn_frame, text="Delete Record", fg_color=DANGER, text_color=WHITE, font=BUTTON_FONT, width=150, command=self.delete_fee).grid(row=0, column=2, padx=10)
        ctk.CTkButton(btn_frame, text="Clear Form", fg_color=WARNING, text_color=BLACK, font=BUTTON_FONT, width=150, command=self.clear_form).grid(row=0, column=3, padx=10)

    # =====================================================
    # FORM HELPERS
    # =====================================================
    def create_entry(self, parent, text, variable, row, col):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.grid(row=row, column=col, sticky="ew", padx=20, pady=(15, 0))
        ctk.CTkLabel(frame, text=text, text_color=TEXT, font=NORMAL_FONT).pack(anchor="w", pady=(0, 2))
        ctk.CTkEntry(
            frame, textvariable=variable, fg_color=SECONDARY, border_color=BORDER, 
            border_width=1, text_color=TEXT, height=35
        ).pack(fill="x")

    def create_combobox(self, parent, text, variable, values, row, col):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.grid(row=row, column=col, sticky="ew", padx=20, pady=(15, 0))
        ctk.CTkLabel(frame, text=text, text_color=TEXT, font=NORMAL_FONT).pack(anchor="w", pady=(0, 2))
        ctk.CTkComboBox(
            frame, variable=variable, values=values, state="readonly", fg_color=SECONDARY, 
            border_color=BORDER, text_color=TEXT, dropdown_fg_color=CARD, dropdown_text_color=TEXT, height=35
        ).pack(fill="x")

    # =====================================================
    # LOGIC METHODS (Ledger, Selection, Filtering)
    # =====================================================
    def load_students_ledger(self):
        keyword = self.search_student_var.get().strip()
        students = dao.search_students(keyword) if keyword else dao.get_all_students()

        # Clear existing cards
        for widget in self.student_list_frame.winfo_children():
            widget.destroy()

        for student in students:
            card = ctk.CTkFrame(self.student_list_frame, fg_color=SECONDARY, corner_radius=8)
            card.pack(fill="x", pady=5, padx=5)

            info = f"{student.first_name} {student.last_name}\nClass: {student.class_name}-{student.section} | Adm: {student.admission_no}"
            ctk.CTkLabel(card, text=info, justify="left", font=NORMAL_FONT, text_color=TEXT).pack(side="left", padx=15, pady=10)
            
            ctk.CTkButton(
                card, text="ACCESS", width=70, fg_color=PRIMARY, text_color=BLACK, font=BUTTON_FONT, 
                hover_color=SUCCESS, command=lambda s=student: self.select_student(s)
            ).pack(side="right", padx=15)

    def select_student(self, student):
        """Sets active student context and loads all their varied fee records"""
        self.selected_student_id = student.id
        self.active_student_label.configure(
            text=f"ACTIVE RECORD: {student.first_name.upper()} {student.last_name.upper()}  [{student.admission_no}]", 
            text_color=PRIMARY
        )
        self.clear_form()
        self.load_student_specific_fees()
        self.tabview.set("Student Fee Records") # Switch back to records view

    def load_student_specific_fees(self):
        if not self.selected_student_id:
            return

        self.table.delete(*self.table.get_children())
        all_fees = dao.get_all_fees()
        
        total_paid = 0.0
        total_pending = 0.0

        for fee in all_fees:
            if fee.student_id == self.selected_student_id:
                self.table.insert("", "end", iid=fee.id, values=(
                    fee.id, fee.receipt_no, fee.fee_type,
                    fee.amount, fee.discount, fee.paid_amount, fee.balance, 
                    fee.payment_status, fee.payment_date
                ))
                total_paid += float(fee.paid_amount or 0)
                total_pending += float(fee.balance or 0)

        self.total_paid_label.configure(text=f"TOTAL PAID: ₹ {total_paid:,.2f}")
        self.total_pending_label.configure(text=f"TOTAL PENDING: ₹ {total_pending:,.2f}")

    def select_fee_record(self, event):
        selected = self.table.focus()
        if not selected:
            return
            
        fee = dao.get_fee(int(selected))
        if not fee:
            return

        self.selected_fee_id = fee.id
        self.receipt_var.set(str(fee.receipt_no or ""))
        self.fee_type_var.set(str(fee.fee_type or ""))
        self.amount_var.set(str(fee.amount or ""))
        self.discount_var.set(str(fee.discount or "0"))
        self.paid_var.set(str(fee.paid_amount or ""))
        self.balance_var.set(str(fee.balance or ""))
        self.mode_var.set(str(fee.payment_mode or ""))
        self.status_var.set(str(fee.payment_status or ""))
        self.date_var.set(str(fee.payment_date or ""))

        self.remarks_text.delete("0.0", ctk.END)
        self.remarks_text.insert(ctk.END, str(fee.remarks or ""))

        self.tabview.set("Process Transaction") # Auto-switch to the form tab to edit

    # =====================================================
    # CRUD OPERATIONS
    # =====================================================
    def collect_fee(self):
        if not self.selected_student_id:
            messagebox.showwarning("Warning", "Select a student from the ledger first.")
            return
            
        if self.receipt_var.get().strip() == "":
            self.receipt_var.set(dao.generate_receipt_no())

        status = dao.collect_fee(
            self.selected_student_id, self.receipt_var.get(), self.fee_type_var.get(),
            float(self.amount_var.get() or 0), float(self.discount_var.get() or 0),
            float(self.paid_var.get() or 0), float(self.balance_var.get() or 0),
            self.mode_var.get(), self.status_var.get(), self.date_var.get(),
            self.remarks_text.get("0.0", ctk.END).strip()
        )
        
        if status:
            messagebox.showinfo("Success", "Transaction Logged Successfully.")
            self.clear_form()
            self.load_student_specific_fees()
            self.tabview.set("Student Fee Records")
        else:
            messagebox.showerror("Error", "Transaction Failed.")

    def update_fee(self):
        if not self.selected_fee_id or not self.selected_student_id:
            messagebox.showwarning("Warning", "Select a fee record to update.")
            return

        status = dao.update_fee(
            self.selected_fee_id, self.selected_student_id, self.receipt_var.get(), self.fee_type_var.get(),
            float(self.amount_var.get() or 0), float(self.discount_var.get() or 0),
            float(self.paid_var.get() or 0), float(self.balance_var.get() or 0),
            self.mode_var.get(), self.status_var.get(), self.date_var.get(),
            self.remarks_text.get("0.0", ctk.END).strip()
        )
        
        if status:
            messagebox.showinfo("Success", "Record Updated Successfully.")
            self.clear_form()
            self.load_student_specific_fees()
            self.tabview.set("Student Fee Records")
        else:
            messagebox.showerror("Error", "Update Failed.")

    def delete_fee(self):
        if not self.selected_fee_id:
            messagebox.showwarning("Warning", "Select a fee record to delete.")
            return
            
        if messagebox.askyesno("Confirm", "Do you really want to void this transaction?"):
            if dao.cancel_fee(self.selected_fee_id):
                messagebox.showinfo("Success", "Transaction Voided.")
                self.clear_form()
                self.load_student_specific_fees()
                self.tabview.set("Student Fee Records")
            else:
                messagebox.showerror("Error", "Void Operation Failed.")

    def clear_form(self):
        self.selected_fee_id = None
        self.receipt_var.set("")
        self.fee_type_var.set("")
        self.amount_var.set("")
        self.discount_var.set("0")
        self.paid_var.set("")
        self.balance_var.set("")
        self.mode_var.set("")
        self.status_var.set("Paid")
        self.date_var.set("")
        self.remarks_text.delete("0.0", ctk.END)

    def close(self):
        self.window.destroy()


if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    root = ctk.CTk()
    root.withdraw()
    FeeWindow(root)
    root.mainloop()