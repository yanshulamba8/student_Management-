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


FIRST_NAMES = [
    "Aarav", "Vivaan", "Aditya", "Rahul", "Rohan",
    "Ananya", "Priya", "Sneha", "Pooja", "Diya",
    "Arjun", "Krishna", "Karan", "Ritika", "Meera",
    "Aryan", "Kabir", "Ishita", "Neha", "Sakshi",
    "Tanya", "Dev", "Siddharth", "Simran", "Yash"
]

LAST_NAMES = [
    "Sharma", "Verma", "Gupta", "Patel", "Singh",
    "Yadav", "Joshi", "Kumar", "Chauhan", "Mishra",
    "Mehta", "Bhatia", "Reddy", "Nair", "Das"
]

CITIES = [
    "Delhi", "Mumbai", "Jaipur", "Lucknow", 
    "Bhopal", "Chandigarh", "Pune", "Kolkata", "Bengaluru"
]

FEE_TYPES = [
    "Tuition",
    "Transport",
    "Exam",
    "Library",
    "Hostel",
    "Annual Fee",
    "Sports & Games"
]

PAYMENT_MODES = [
    "Cash",
    "UPI",
    "Card",
    "Net Banking",
    "Cheque"
]

REMARKS_POOL = [
    "Paid on time",
    "Early bird discount applied",
    "Sibling discount granted",
    "Partial installment paid",
    "Scholarship waiver applied",
    "Late fee waiver granted",
    "Cheque cleared",
    "Pending installment balance",
    "Final installment remaining"
]


def insert_dummy_students(count=100):

    session = dao.session

    # Don't insert twice
    if session.query(Student).count() > 0:
        print("Dummy students already exist.")
        return

    print("Creating comprehensive dummy students dataset...")

    for i in range(1, count + 1):

        admission = f"ADM{i:04d}"
        roll = f"R{i:04d}"

        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)

        # 10% chance of student being inactive (transferred/dropped out)
        is_active = random.choices([True, False], weights=[0.9, 0.1])[0]

        # 5% chance of optional fields being missing (testing null safety)
        has_email = random.choice([True, True, True, False])
        has_mother_name = random.choice([True, True, False])

        # Gender variation
        gender = random.choices(["Male", "Female", "Other"], weights=[0.48, 0.48, 0.04])[0]

        # Admission date between 1 and 3 years ago
        days_ago = random.randint(30, 1000)
        adm_date = date.today() - timedelta(days=days_ago)

        student = Student(
            admission_no=admission,
            roll_no=roll,
            first_name=first,
            last_name=last,
            gender=gender,
            dob=date(2008, 1, 1) + timedelta(days=random.randint(0, 3000)),
            class_name=str(random.randint(1, 12)),
            section=random.choice(["A", "B", "C", "D"]),
            father_name="Mr. " + last,
            mother_name="Mrs. " + last if has_mother_name else None,
            phone="9" + "".join(random.choice("0123456789") for _ in range(9)),
            email=f"{first.lower()}{i}@gmail.com" if has_email else None,
            address="House No. " + str(random.randint(1, 500)) + f", Sector {random.randint(1, 50)}",
            city=random.choice(CITIES),
            state="India",
            pincode=f"1100{random.randint(10, 99)}",
            photo="",
            admission_date=adm_date,
            active=is_active
        )

        session.add(student)

    session.commit()
    print(f"{count} students inserted successfully.")


def insert_dummy_fees():

    session = dao.session

    if session.query(Fee).count() > 0:
        print("Dummy fees already exist.")
        return

    students = session.query(Student).all()

    print("Creating comprehensive fee records...")

    receipt = 1

    for student in students:

        # Inactive students have fewer/no recent fee transactions
        num_transactions = random.randint(1, 2) if not student.active else random.randint(2, 5)

        for tr in range(1, num_transactions + 1):

            fee_type = random.choice(FEE_TYPES)
            base_amount = random.choice([1500, 2500, 3500, 5000, 7500, 12000])

            # Determine Payment Scenario: Paid (60%), Partial (25%), Pending (15%)
            payment_status = random.choices(["Paid", "Partial", "Pending"], weights=[0.60, 0.25, 0.15])[0]

            # Discount logic (0 to 1500)
            discount = random.choice([0, 0, 0, 200, 500, 1000]) if base_amount > 2000 else 0
            net_amount = max(0, base_amount - discount)

            if payment_status == "Paid":
                paid_amount = net_amount
                balance = 0
                payment_mode = random.choice(PAYMENT_MODES)
                payment_date = date.today() - timedelta(days=random.randint(1, 300))
                remarks = random.choice([r for r in REMARKS_POOL if "Partial" not in r and "Pending" not in r])

            elif payment_status == "Partial":
                # Paid partially (between 20% and 80% of net amount)
                paid_amount = round((net_amount * random.uniform(0.2, 0.8)), -2)
                paid_amount = max(500, min(paid_amount, net_amount - 100))
                balance = net_amount - paid_amount
                payment_mode = random.choice(PAYMENT_MODES)
                payment_date = date.today() - timedelta(days=random.randint(1, 120))
                remarks = "Partial installment paid. Balance remaining."

            else:  # Pending / Unpaid
                paid_amount = 0
                balance = net_amount
                payment_mode = "N/A"
                payment_date = None  # No payment date yet
                remarks = "Fee payment pending / Overdue."

            fee = Fee(
                student_id=student.id,
                receipt_no=f"RCPT{receipt:06d}",
                fee_type=fee_type,
                amount=base_amount,
                discount=discount,
                paid_amount=paid_amount,
                balance=balance,
                payment_mode=payment_mode,
                payment_status=payment_status,
                payment_date=payment_date,
                remarks=remarks,
                active=True
            )

            receipt += 1
            session.add(fee)

    session.commit()
    print("Dummy fee records inserted successfully.")


if __name__ == "__main__":

    insert_dummy_students(100)
    insert_dummy_fees()

    print("All diverse dummy data created successfully.")