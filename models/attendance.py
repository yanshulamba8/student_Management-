"""
==========================================================
Student Management System
Attendance Model
==========================================================
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from database import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    
    # Target date for the attendance record
    record_date = Column(Date, nullable=False)
    
    # Status: "Present", "Absent", "Leave", "Half-Day"
    status = Column(String(20), nullable=False, default="Present")
    
    remarks = Column(String(255), nullable=True)
    
    active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Establish relationship back to the Student model
    student = relationship("Student", backref="attendance_records")

    def __repr__(self):
        return f"<Attendance(id={self.id}, date='{self.record_date}', status='{self.status}')>"