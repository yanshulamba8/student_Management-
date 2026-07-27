"""
==========================================================
Student Management System
Database Configuration
==========================================================
"""

import pymysql

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from config import *

# ==========================================================
# CREATE DATABASE
# ==========================================================

def create_database():
    connection = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD
    )
    cursor = connection.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    connection.commit()
    cursor.close()
    connection.close()

create_database()

# ==========================================================
# ENGINE
# ==========================================================

DATABASE_URL = (
    f"mysql+pymysql://"
    f"{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}"
    f"/{DB_NAME}"
)

engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True
)

# ==========================================================
# BASE
# ==========================================================

Base = declarative_base()

# ==========================================================
# SESSION
# ==========================================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# ==========================================================
# SESSION FUNCTIONS
# ==========================================================

def get_session():
    return SessionLocal()


def save(session):
    try:
        session.commit()
        return True
    except Exception as e:
        print(e)
        session.rollback()
        return False


def close(session):
    session.close()

# ==========================================================
# CREATE TABLES
# ==========================================================

def create_tables():
    from models.student import Student
    from models.fee import Fee
    from models.user import User
    from models.attendance import Attendance

    Base.metadata.create_all(bind=engine)

# ==========================================================
# DROP TABLES
# ==========================================================

def drop_tables():
    from models.student import Student
    from models.fee import Fee
    from models.user import User
    from models.attendance import Attendance

    Base.metadata.drop_all(bind=engine)

# ==========================================================
# RESET DATABASE
# ==========================================================

def reset_database():
    drop_tables()
    create_tables()

# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":
    create_tables()
    print("Database Ready")