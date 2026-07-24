"""
==========================================================
Student Management System
User Model
==========================================================
"""

from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime
)

from database import Base


class User(Base):

    __tablename__ = "users"

    # ======================================================
    # PRIMARY KEY
    # ======================================================

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # ======================================================
    # LOGIN DETAILS
    # ======================================================

    username = Column(
        String(50),
        unique=True,
        nullable=False
    )

    password = Column(
        String(255),
        nullable=False
    )

    # ======================================================
    # USER DETAILS
    # ======================================================

    full_name = Column(
        String(100),
        nullable=False
    )

    role = Column(
        String(20),
        default="Admin"
    )

    active = Column(
        Boolean,
        default=True
    )

    # ======================================================
    # TIMESTAMPS
    # ======================================================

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
    # STRING REPRESENTATION
    # ======================================================

    def __repr__(self):

        return (
            f"<User("
            f"id={self.id}, "
            f"username='{self.username}', "
            f"role='{self.role}'"
            f")>"
        )