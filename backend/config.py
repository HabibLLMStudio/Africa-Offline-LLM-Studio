"""
=========================================================
Local LLM Studio
Configuration File

Author: Habib Aliyu Yunus
Competition:
Africa Deep Tech Laptop LLM Challenge 2026
=========================================================
"""

from pathlib import Path

# =========================================================
# PROJECT INFORMATION
# =========================================================

PROJECT_NAME = "Local LLM Studio"

VERSION = "5.0.0"

AUTHOR = "Habib Aliyu Yunus"

DESCRIPTION = "Offline AI Workspace for Africa"

# =========================================================
# PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

DATABASE_DIR = BASE_DIR / "database"

MODEL_FILES_DIR = BASE_DIR / "model_files"

DOCUMENT_DIR = BASE_DIR / "documents"

LOG_DIR = BASE_DIR / "logs"

# Automatically create folders

DATABASE_DIR.mkdir(exist_ok=True)

MODEL_FILES_DIR.mkdir(exist_ok=True)

DOCUMENT_DIR.mkdir(exist_ok=True)

LOG_DIR.mkdir(exist_ok=True)

# =========================================================
# DATABASE
# =========================================================

DATABASE_NAME = "local_llm.db"

DATABASE_PATH = DATABASE_DIR / DATABASE_NAME

# =========================================================
# LOCAL MODEL
# =========================================================

DEFAULT_MODEL = "TinyLlama"

MODEL_FILE = MODEL_FILES_DIR / "tinyllama.gguf"

# =========================================================
# FASTAPI
# =========================================================

HOST = "127.0.0.1"

PORT = 8000

DEBUG = True

# =========================================================
# AI SETTINGS
# =========================================================

TEMPERATURE = 0.7

TOP_P = 0.9

MAX_NEW_TOKENS = 512

CONTEXT_WINDOW = 2048

REPEAT_PENALTY = 1.1

# =========================================================
# CHAT SETTINGS
# =========================================================

MAX_HISTORY = 100

AUTO_SAVE = True

STREAM_RESPONSE = True

# =========================================================
# FILE UPLOADS
# =========================================================

SUPPORTED_DOCUMENTS = [

    ".pdf",

    ".docx",

    ".txt",

    ".csv"

]

MAX_UPLOAD_SIZE = 50 * 1024 * 1024

# =========================================================
# APPLICATION SETTINGS
# =========================================================

DEFAULT_THEME = "light"

DEFAULT_LANGUAGE = "English"

ENABLE_VOICE = False

ENABLE_RAG = False

ENABLE_ANALYTICS = True