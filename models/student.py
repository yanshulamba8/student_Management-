"""
==========================================================
Student Management System
Student Model
==========================================================
"""

from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    Boolean,
    Text
)

from sqlalchemy.orm import relationship

from database import Base


class Student(Base):

    __tablename__ = "students"

    # ======================================================
    # PRIMARY KEY
    # ======================================================

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # ======================================================
    # BASIC DETAILS
    # ======================================================

    admission_no = Column(
        String(20),
        unique=True,
        nullable=False
    )

    roll_no = Column(
        String(20),
        unique=True,
        nullable=False
    )

    first_name = Column(
        String(50),
        nullable=False
    )

    last_name = Column(
        String(50),
        nullable=False
    )

    gender = Column(
        String(10),
        nullable=False
    )

    dob = Column(
        Date,
        nullable=False
    )

    # ======================================================
    # ACADEMIC DETAILS
    # ======================================================

    class_name = Column(
        String(20),
        nullable=False
    )

    section = Column(
        String(10),
        nullable=False
    )

    # ======================================================
    # PARENT DETAILS
    # ======================================================

    father_name = Column(
        String(100),
        nullable=False
    )

    mother_name = Column(
        String(100),
        nullable=True
    )

    # ======================================================
    # CONTACT
    # ======================================================

    phone = Column(
        String(15),
        nullable=False
    )

    email = Column(
        String(100),
        nullable=True
    )

    address = Column(
        Text,
        nullable=True
    )

    city = Column(
        String(50),
        nullable=True
    )

    state = Column(
        String(50),
        nullable=True
    )

    pincode = Column(
        String(10),
        nullable=True
    )

    # ======================================================
    # PHOTO
    # ======================================================

    photo = Column(
        String(255),
        default=""
    )

    # ======================================================
    # STATUS
    # ======================================================

    active = Column(
        Boolean,
        default=True
    )

    # ======================================================
    # DATES
    # ======================================================

    admission_date = Column(
        Date,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # ======================================================
    # RELATIONSHIP
    # ======================================================

    fees = relationship(
        "Fee",
        back_populates="student",
        cascade="all, delete-orphan"
    )

    # ======================================================
    # STRING REPRESENTATION
    # ======================================================

    def __repr__(self):

        return (
            f"<Student("
            f"id={self.id}, "
            f"admission_no='{self.admission_no}', "
            f"name='{self.first_name} {self.last_name}'"
            f")>"
        )