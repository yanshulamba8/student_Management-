from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    DateTime,
    Boolean,
    ForeignKey,
)

from sqlalchemy.orm import relationship

from database import Base


class Fee(Base):
    __tablename__ = "fees"

    id = Column(Integer, primary_key=True, autoincrement=True)

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )

    receipt_no = Column(
        String(30),
        unique=True,
        nullable=False
    )

    fee_type = Column(
        String(50),
        nullable=False
    )

    amount = Column(
        Float,
        nullable=False
    )

    discount = Column(
        Float,
        default=0
    )

    paid_amount = Column(
        Float,
        default=0
    )

    balance = Column(
        Float,
        default=0
    )

    payment_mode = Column(
        String(30)
    )

    payment_status = Column(
        String(20)
    )

    payment_date = Column(
        Date
    )

    remarks = Column(
        String(255)
    )

    active = Column(
        Boolean,
        default=True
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

    student = relationship(
        "Student",
        back_populates="fees"
    )