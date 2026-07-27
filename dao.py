"""
==========================================================
Student Management System
DAO (Data Access Object)
==========================================================
"""

from sqlalchemy import func
from sqlalchemy.orm import joinedload

from database import get_session, save, close
from models.student import Student
from models.fee import Fee
from models.user import User

import bcrypt
from datetime import date


class DAO:

    def __init__(self):

        self.session = get_session()

    # =====================================================
    # USER METHODS
    # =====================================================

    def create_admin(
        self,
        username,
        password,
        full_name="Administrator"
    ):

        user = self.session.query(User).filter(
            User.username == username
        ).first()

        if user:
            return False

        hashed = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        ).decode()

        user = User(

            username=username,

            password=hashed,

            full_name=full_name,

            role="Admin"

        )

        self.session.add(user)

        return save(self.session)

    def login(

        self,

        username,

        password

    ):

        user = self.session.query(User).filter(

            User.username == username,

            User.active == True

        ).first()

        if not user:

            return None

        if bcrypt.checkpw(

            password.encode(),

            user.password.encode()

        ):

            return user

        return None

    # =====================================================
    # STUDENT METHODS
    # =====================================================

    def add_student(

        self,

        admission_no,

        roll_no,

        first_name,

        last_name,

        gender,

        dob,

        class_name,

        section,

        father_name,

        mother_name,

        phone,

        email,

        address,

        city,

        state,

        pincode,

        photo,

        admission_date

    ):

        student = Student(

            admission_no=admission_no,

            roll_no=roll_no,

            first_name=first_name,

            last_name=last_name,

            gender=gender,

            dob=dob,

            class_name=class_name,

            section=section,

            father_name=father_name,

            mother_name=mother_name,

            phone=phone,

            email=email,

            address=address,

            city=city,

            state=state,

            pincode=pincode,

            photo=photo,

            admission_date=admission_date,

            active=True

        )

        self.session.add(student)

        return save(self.session)

    def get_all_students(self):

        return self.session.query(Student).filter(

            Student.active == True

        ).order_by(

            Student.id.desc()

        ).all()

    def get_student(

        self,

        student_id

    ):

        return self.session.query(Student).filter(

            Student.id == student_id,

            Student.active == True

        ).first()

    def search_students(

        self,

        keyword

    ):

        keyword = f"%{keyword}%"

        return self.session.query(Student).filter(

            Student.active == True,

            (

                Student.first_name.like(keyword)

                |

                Student.last_name.like(keyword)

                |

                Student.admission_no.like(keyword)

                |

                Student.roll_no.like(keyword)

                |

                Student.phone.like(keyword)

            )

        ).all()
    
    def update_student(

        self,

        student_id,

        admission_no,

        roll_no,

        first_name,

        last_name,

        gender,

        dob,

        class_name,

        section,

        father_name,

        mother_name,

        phone,

        email,

        address,

        city,

        state,

        pincode,

        photo,

        admission_date

    ):

         student = self.session.query(Student).filter(

            Student.id == student_id,

            Student.active == True

        ).first()

         if not student:

           return False

         student.admission_no = admission_no
         student.roll_no = roll_no
         student.first_name = first_name
         student.last_name = last_name
         student.gender = gender
         student.dob = dob
         student.class_name = class_name
         student.section = section
         student.father_name = father_name
         student.mother_name = mother_name
         student.phone = phone
         student.email = email
         student.address = address
         student.city = city
         student.state = state
         student.pincode = pincode
         student.photo = photo
         student.admission_date = admission_date

         return save(self.session)

    def delete_student(

        self,

        student_id

    ):

        student = self.session.query(Student).filter(

            Student.id == student_id,

            Student.active == True

        ).first()

        if not student:

            return False

        student.active = False

        return save(self.session)

    def restore_student(

        self,

        student_id

    ):

        student = self.session.query(Student).filter(

            Student.id == student_id

        ).first()

        if not student:

            return False

        student.active = True

        return save(self.session)

    def get_deleted_students(self):

        return self.session.query(Student).filter(

            Student.active == False

        ).order_by(

            Student.id.desc()

        ).all()

    def total_students(self):

        return self.session.query(

            func.count(Student.id)

        ).filter(

            Student.active == True

        ).scalar()

    # =====================================================
    # FEE METHODS
    # =====================================================

    def collect_fee(

        self,

        student_id,

        receipt_no,

        fee_type,

        amount,

        discount,

        paid_amount,

        balance,

        payment_mode,

        payment_status,

        payment_date,

        remarks

    ):

        fee = Fee(

            student_id=student_id,

            receipt_no=receipt_no,

            fee_type=fee_type,

            amount=amount,

            discount=discount,

            paid_amount=paid_amount,

            balance=balance,

            payment_mode=payment_mode,

            payment_status=payment_status,

            payment_date=payment_date,

            remarks=remarks,

            active=True

        )

        self.session.add(fee)

        return save(self.session)

    def get_all_fees(self):

        return self.session.query(Fee).options(

            joinedload(Fee.student)

        ).filter(

            Fee.active == True

        ).order_by(

            Fee.id.desc()

        ).all()

    def get_fee(

        self,

        fee_id

    ):

        return self.session.query(Fee).filter(

            Fee.id == fee_id,

            Fee.active == True

        ).first()

    def search_fees(

        self,

        keyword

    ):

        keyword = f"%{keyword}%"

        return self.session.query(Fee).join(Student).filter(

            Fee.active == True,

            (

                Fee.receipt_no.like(keyword)

                |

                Fee.fee_type.like(keyword)

                |

                Student.first_name.like(keyword)

                |

                Student.last_name.like(keyword)

            )

        ).all()
    

    def update_fee(

        self,

        fee_id,

        student_id,

        receipt_no,

        fee_type,

        amount,

        discount,

        paid_amount,

        balance,

        payment_mode,

        payment_status,

        payment_date,

        remarks

    ):

         fee = self.session.query(Fee).filter(

            Fee.id == fee_id,

            Fee.active == True

        ).first()

         if not fee:

            return False

         fee.student_id = student_id
         fee.receipt_no = receipt_no
         fee.fee_type = fee_type
         fee.amount = amount
         fee.discount = discount
         fee.paid_amount = paid_amount
         fee.balance = balance
         fee.payment_mode = payment_mode
         fee.payment_status = payment_status
         fee.payment_date = payment_date
         fee.remarks = remarks

         return save(self.session)

    def cancel_fee(

        self,

        fee_id

    ):

        fee = self.session.query(Fee).filter(

            Fee.id == fee_id,

            Fee.active == True

        ).first()

        if not fee:

            return False

        fee.active = False

        return save(self.session)

    def restore_fee(

        self,

        fee_id

    ):

        fee = self.session.query(Fee).filter(

            Fee.id == fee_id

        ).first()

        if not fee:

            return False

        fee.active = True

        return save(self.session)

    def total_fee_collection(self):

        total = self.session.query(

            func.sum(Fee.paid_amount)

        ).filter(

            Fee.active == True

        ).scalar()

        return total if total else 0

    def total_pending_fee(self):

        total = self.session.query(

            func.sum(Fee.balance)

        ).filter(

            Fee.active == True

        ).scalar()

        return total if total else 0

    def total_fee_records(self):

        return self.session.query(

            func.count(Fee.id)

        ).filter(

            Fee.active == True

        ).scalar()

    def recent_students(

        self,

        limit=5

    ):

        return self.session.query(Student).filter(

            Student.active == True

        ).order_by(

            Student.id.desc()

        ).limit(limit).all()

    def recent_fees(

        self,

        limit=5

    ):

        return self.session.query(Fee).options(

            joinedload(Fee.student)

        ).filter(

            Fee.active == True

        ).order_by(

            Fee.id.desc()

        ).limit(limit).all()

    def dashboard_data(self):

        data = {

            "students": self.total_students(),

            "fee_collection": self.total_fee_collection(),

            "pending_fee": self.total_pending_fee(),

            "fee_records": self.total_fee_records(),

            "recent_students": self.recent_students(),

            "recent_fees": self.recent_fees()

        }

        return data

    def admission_exists(

        self,

        admission_no

    ):

        return self.session.query(Student).filter(

            Student.admission_no == admission_no

        ).first() is not None

    def roll_exists(

        self,

        roll_no

    ):

        return self.session.query(Student).filter(

            Student.roll_no == roll_no

        ).first() is not None

    def receipt_exists(

        self,

        receipt_no

    ):

        return self.session.query(Fee).filter(

            Fee.receipt_no == receipt_no

        ).first() is not None
    
        # =====================================================
    # PASSWORD METHODS
    # =====================================================

    def change_password(

        self,

        user_id,

        old_password,

        new_password

    ):

        user = self.session.query(User).filter(

            User.id == user_id,

            User.active == True

        ).first()

        if not user:

            return False

        if not bcrypt.checkpw(

            old_password.encode(),

            user.password.encode()

        ):

            return False

        hashed = bcrypt.hashpw(

            new_password.encode(),

            bcrypt.gensalt()

        ).decode()

        user.password = hashed

        return save(self.session)

    # =====================================================
    # USER METHODS
    # =====================================================

    def get_all_users(self):

        return self.session.query(User).filter(

            User.active == True

        ).order_by(

            User.id.asc()

        ).all()

    def get_user(

        self,

        user_id

    ):

        return self.session.query(User).filter(

            User.id == user_id

        ).first()

    # =====================================================
    # AUTO GENERATORS
    # =====================================================

    def generate_admission_no(self):

        total = self.session.query(

            func.count(Student.id)

        ).scalar()

        return f"ADM{total + 1:04d}"

    def generate_roll_no(self):

        total = self.session.query(

            func.count(Student.id)

        ).scalar()

        return f"R{total + 1:04d}"

    def generate_receipt_no(self):

        total = self.session.query(

            func.count(Fee.id)

        ).scalar()

        return f"RCPT{total + 1:05d}"

    # =====================================================
    # DATABASE INITIALIZATION
    # =====================================================

    def initialize(self):

        admin = self.session.query(User).filter(

            User.username == "admin"

        ).first()

        if admin is None:

            self.create_admin(

                username="admin",

                password="admin123",

                full_name="System Administrator"

            )

    # =====================================================
    # SESSION
    # =====================================================

    def commit(self):

        return save(self.session)

    def rollback(self):

        self.session.rollback()

    def close(self):

        close(self.session)


# ==========================================================
# SINGLE DAO OBJECT
# ==========================================================

dao = DAO()



# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    dao.initialize()

    print("=" * 50)
    print("DAO TEST")
    print("=" * 50)

    print("Total Students       :", dao.total_students())
    print("Total Fee Records    :", dao.total_fee_records())
    print("Fee Collection       :", dao.total_fee_collection())
    print("Pending Fee          :", dao.total_pending_fee())

    print("\nRecent Students")

    for student in dao.recent_students():
        print(
            student.admission_no,
            student.first_name,
            student.last_name,
            student.class_name,
            student.section
        )

    print("\nRecent Fees")

    for fee in dao.recent_fees():
        print(
            fee.receipt_no,
            fee.student.first_name,
            fee.paid_amount
        )

# =====================================================
    # ATTENDANCE METHODS
    # =====================================================

    def mark_attendance(self, student_id, record_date, status, remarks=""):
        """Marks or updates attendance for a specific student on a specific date."""
        from models.attendance import Attendance
        
        existing_record = self.session.query(Attendance).filter(
            Attendance.student_id == student_id,
            Attendance.record_date == record_date,
            Attendance.active == True
        ).first()

        if existing_record:
            existing_record.status = status
            existing_record.remarks = remarks
        else:
            new_record = Attendance(
                student_id=student_id,
                record_date=record_date,
                status=status,
                remarks=remarks
            )
            self.session.add(new_record)
            
        return self.commit()

    def get_class_roster_with_attendance(self, class_name, section, target_date):
        """Fetches all students in a class/section with their attendance status for a specific date."""
        from models.student import Student
        from models.attendance import Attendance
        
        students = self.session.query(Student).filter(
            Student.class_name == class_name,
            Student.section == section,
            Student.active == True
        ).order_by(Student.roll_no).all()

        roster = []
        for student in students:
            record = self.session.query(Attendance).filter(
                Attendance.student_id == student.id,
                Attendance.record_date == target_date,
                Attendance.active == True
            ).first()
            
            roster.append({
                "student": student,
                "status": record.status if record else "Present", # Default to Present
                "remarks": record.remarks if record else ""
            })
            
        return roster