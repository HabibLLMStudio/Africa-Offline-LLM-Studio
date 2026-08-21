"""
=========================================================
Local LLM Studio

Health API

Author:
Habib Aliyu Yunus

Competition:
Africa Deep Tech Laptop LLM Challenge 2026

=========================================================
"""

from fastapi import APIRouter
from datetime import datetime

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("/")
def health():

    return {

        "status": "online",

        "application": "Local LLM Studio",

        "version": "5.0.0",

        "backend": "FastAPI",

        "database": "SQLite",

        "model": "TinyLlama",

        "timestamp": datetime.now().isoformat()

    }