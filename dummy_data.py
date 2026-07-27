"""
==========================================================
Student Management System
Dummy Data Generator (Edge Cases & Comprehensive Coverage)
==========================================================
"""

import random
from datetime import date, timedelta

from dao import dao
from models.student import Student
from models.fee import Fee
from models.attendance import Attendance


FIRST_NAMES = ["Aarav", "Vivaan", "Aditya", "Rahul", "Rohan", "Ananya", "Priya", "Sneha", "Pooja", "Diya"]
LAST_NAMES = ["Sharma", "Verma", "Gupta", "Patel", "Singh", "Yadav", "Joshi", "Kumar", "Chauhan", "Mishra"]
CITIES = ["Delhi", "Mumbai", "Jaipur", "Lucknow", "Bhopal", "Chandigarh", "Pune", "Bengaluru"]
FEE_TYPES = ["Tuition", "Transport", "Exam", "Library", "Annual Fee"]
PAYMENT_MODES = ["Cash", "UPI", "Card", "Net Banking", "Cheque"]

def insert_dummy_students(count=50):
    session = dao.session
    if session.query(Student).count() > 0:
        return

    for i in range(1, count + 1):
        adm_date = date.today() - timedelta(days=random.randint(30, 1000))
        student = Student(
            admission_no=f"ADM{i:04d}",
            roll_no=f"R{i:04d}",
            first_name=random.choice(FIRST_NAMES),
            last_name=random.choice(LAST_NAMES),
            gender=random.choice(["Male", "Female"]),
            dob=date(2008, 1, 1) + timedelta(days=random.randint(0, 3000)),
            class_name=str(random.randint(9, 10)), # Keep to 2 classes for easier testing
            section=random.choice(["A", "B"]),
            father_name="Mr. " + random.choice(LAST_NAMES),
            phone="9" + "".join(random.choice("0123456789") for _ in range(9)),
            city=random.choice(CITIES),
            admission_date=adm_date,
            active=True
        )
        session.add(student)
    session.commit()
    print(f"{count} students inserted.")

def insert_dummy_fees():
    session = dao.session
    if session.query(Fee).count() > 0: return
    students = session.query(Student).all()
    receipt = 1

    for student in students:
        fee = Fee(
            student_id=student.id,
            receipt_no=f"RCPT{receipt:06d}",
            fee_type=random.choice(FEE_TYPES),
            amount=5000, discount=0, paid_amount=5000, balance=0,
            payment_mode=random.choice(PAYMENT_MODES),
            payment_status="Paid", payment_date=date.today() - timedelta(days=5),
            remarks="Paid on time", active=True
        )
        receipt += 1
        session.add(fee)
    session.commit()
    print("Fee records inserted.")

def insert_dummy_attendance(days_back=30):
    session = dao.session
    if session.query(Attendance).count() > 0:
        return

    print("Generating mathematically realistic attendance records...")
    students = session.query(Student).filter(Student.active == True).all()
    start_date = date.today() - timedelta(days=days_back)
    
    statuses = ["Present", "Absent", "Leave", "Half-Day"]
    weights = [0.88, 0.07, 0.03, 0.02]
    
    leave_remarks = ["Sick leave", "Family emergency", "Medical appointment"]
    absent_remarks = ["Unexcused absence", "No call", "Bus missed", ""]

    for day_offset in range(days_back + 1):
        current_date = start_date + timedelta(days=day_offset)
        
        if current_date.weekday() == 6: # Skip Sundays
            continue

        for student in students:
            status = random.choices(statuses, weights=weights)[0]
            remarks = ""
            if status == "Leave": remarks = random.choice(leave_remarks)
            elif status == "Absent": remarks = random.choice(absent_remarks)
            
            record = Attendance(
                student_id=student.id,
                record_date=current_date,
                status=status,
                remarks=remarks,
                active=True
            )
            session.add(record)
    session.commit()
    print(f"Realistic attendance generated over the last {days_back} days.")

if __name__ == "__main__":
    insert_dummy_students(50)
    insert_dummy_fees()
    insert_dummy_attendance(30)
    print("All diverse dummy data created successfully.")