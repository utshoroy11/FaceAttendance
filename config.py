"""
=========================================
Face Recognition Attendance System
Configuration File
=========================================
"""

import os

# =====================================================
# Application
# =====================================================

APP_NAME = "AI Face Recognition Attendance System"

WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800

# =====================================================
# Theme
# =====================================================

THEME = "dark"          # dark / light
COLOR_THEME = "blue"

FONT = "Segoe UI"

# =====================================================
# Camera
# =====================================================

CAMERA_INDEX = 0

FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# =====================================================
# Face Detection
# =====================================================

CASCADE_PATH = (
    __import__("cv2").data.haarcascades
    + "haarcascade_frontalface_default.xml"
)

FACE_WIDTH = 200
FACE_HEIGHT = 200

TOTAL_FACE_IMAGES = 30

CAPTURE_DELAY = 0.25

# =====================================================
# Project Paths
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSETS_DIR = os.path.join(BASE_DIR, "assets")

STUDENTS_DIR = os.path.join(BASE_DIR, "students")

MODELS_DIR = os.path.join(BASE_DIR, "models")

ATTENDANCE_DIR = os.path.join(BASE_DIR, "attendance")

TEMP_DIR = os.path.join(BASE_DIR, "temp")

DATABASE_PATH = os.path.join(
    BASE_DIR,
    "students.db"
)

TRAINER_FILE = os.path.join(
    MODELS_DIR,
    "trainer.yml"
)

LABELS_FILE = os.path.join(
    MODELS_DIR,
    "labels.pkl"
)

# =====================================================
# Automatically create folders
# =====================================================

for folder in [
    ASSETS_DIR,
    STUDENTS_DIR,
    MODELS_DIR,
    ATTENDANCE_DIR,
    TEMP_DIR
]:
    os.makedirs(folder, exist_ok=True)