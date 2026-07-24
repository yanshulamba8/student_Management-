"""
==========================================================
Student Management System
Main File
==========================================================
"""

import os
import sys


from database import create_tables

# Register SQLAlchemy models
from models.student import Student
from models.fee import Fee
from models.user import User


# ==========================================================
# CREATE TABLES
# ==========================================================

def initialize():

    create_tables()

    # Import here after tables are created
    from dao import dao

    dao.initialize()

    print("=" * 50)
    print("Student Management System Started")
    print("=" * 50)
# ==========================================================
# MAIN
# ==========================================================

def main():

    initialize()
    from gui.login import Login
    Login()


# ==========================
# ================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()