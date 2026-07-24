"""
==========================================================
Student Management System
Configuration File
==========================================================
"""

import os

# ==========================================================
# PROJECT INFORMATION
# ==========================================================

APP_NAME = "Student Management System"
APP_VERSION = "1.0"

# ==========================================================
# BASE DIRECTORY
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==========================================================
# FOLDERS
# ==========================================================

ASSETS_DIR = os.path.join(BASE_DIR, "assets")
ICONS_DIR = os.path.join(ASSETS_DIR, "icons")
PHOTOS_DIR = os.path.join(ASSETS_DIR, "photos")

REPORTS_DIR = os.path.join(BASE_DIR, "reports")
EXPORTS_DIR = os.path.join(BASE_DIR, "exports")
BACKUPS_DIR = os.path.join(BASE_DIR, "backups")
DATABASE_DIR = os.path.join(BASE_DIR, "database")

# Automatically create folders

for folder in (
    ASSETS_DIR,
    ICONS_DIR,
    PHOTOS_DIR,
    REPORTS_DIR,
    EXPORTS_DIR,
    BACKUPS_DIR,
    DATABASE_DIR,
):
    os.makedirs(folder, exist_ok=True)

# ==========================================================
# MYSQL DATABASE
# ==========================================================

DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "school"
DB_USER = "root"
DB_PASSWORD = "Yanshu1507"
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ==========================================================
# WINDOW
# ==========================================================

WINDOW_WIDTH = 1350
WINDOW_HEIGHT = 750
WINDOW_MIN_WIDTH = 1200
WINDOW_MIN_HEIGHT = 700

# ==========================================================
# COLORS (FUTURISTIC / CYBERPUNK THEME)
# ==========================================================

PRIMARY = "#00F0FF"      # Neon Cyan
PRIMARY_DARK = "#008B99" # Darker Cyan for active states

SECONDARY = "#1E1E2E"    # Deep space blue/gray

SUCCESS = "#00FF9D"      # Neon Matrix Green
WARNING = "#FFD700"      # Cyber Yellow
DANGER = "#FF003C"       # Neon Red

WHITE = "#FFFFFF"
BLACK = "#000000"

BACKGROUND = "#09090B"   # Void Black (App Background)
CARD = "#12121A"         # Slightly lighter dark for frames/panels

TEXT = "#E2E8F0"         # Crisp light gray for readable text
TEXT_DIM = "#828291"     # Dimmed text for placeholders
BORDER = "#2D2D3B"       # Subtle panel borders

# ==========================================================
# FONTS
# ==========================================================
# Use a monospaced or sleek sans-serif font for a tech vibe
FONT = "Consolas" 

TITLE_FONT = (FONT, 24, "bold")
HEADER_FONT = (FONT, 16, "bold")
NORMAL_FONT = (FONT, 12)
BUTTON_FONT = (FONT, 12, "bold")
# ==========================================================
# STUDENT SETTINGS
# ==========================================================

PHOTO_WIDTH = 150
PHOTO_HEIGHT = 180

ADMISSION_PREFIX = "ADM"

ROLL_PREFIX = "R"

# ==========================================================
# FEES
# ==========================================================

RECEIPT_PREFIX = "RCPT"

# ==========================================================
# SEARCH
# ==========================================================

SEARCH_DELAY = 300

# ==========================================================
# TABLE
# ==========================================================

TABLE_ROW_HEIGHT = 28

PAGE_SIZE = 20