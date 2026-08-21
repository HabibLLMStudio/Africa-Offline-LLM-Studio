"""
Local LLM Studio
Offline AI Workspace for Africa

Application Entry Point
"""

import os
from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse

from backend.api.chat import router as chat_router
from backend.api.health import router as health_router

APP_NAME = "Local LLM Studio"
APP_VERSION = "2.0.0"
APP_DESCRIPTION = (
    "Africa-focused offline AI workspace "
    "for laptop deployment."
)

app = FastAPI(
    title=APP_NAME,
    description=APP_DESCRIPTION,
    version=APP_VERSION,
)

# ---------------------------------------------------------------------------
# CORS Configuration
# ---------------------------------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# API Routers (/api Prefix Scope)
# ---------------------------------------------------------------------------

api_router = APIRouter(prefix="/api")

# Explicit Status Endpoint to prevent 404 errors on health polling
@api_router.get("/status")
async def get_system_status():
    return {
        "status": "online",
        "engine": "Ollama Active",
        "project": "Africa Deep Tech Laptop LLM Challenge 2026"
    }

# Documents endpoint ensuring a valid iterable list for uploadController.js
@api_router.get("/documents")
async def get_documents():
    return {
        "status": "success",
        "count": 0,
        "documents": []  # Ensures frontend JS .map() receives a proper array
    }

# Attach internal endpoint routers under /api
api_router.include_router(health_router)
api_router.include_router(chat_router)

# Include the combined API router to the main app instance FIRST
app.include_router(api_router)

# ---------------------------------------------------------------------------
# Static File Mounting & Frontend Integration
# ---------------------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "frontend"))

if os.path.exists(FRONTEND_DIR):
    css_dir = os.path.join(FRONTEND_DIR, "css")
    js_dir = os.path.join(FRONTEND_DIR, "js")

    if os.path.exists(css_dir):
        app.mount("/css", StaticFiles(directory=css_dir), name="css")
    if os.path.exists(js_dir):
        app.mount("/js", StaticFiles(directory=js_dir), name="js")

# ---------------------------------------------------------------------------
# Root Endpoint & Static HTML Fallback
# ---------------------------------------------------------------------------

@app.get(
    "/",
    summary="Application interface or information",
    response_description="Serves index.html or fallback application information",
)
def root():
    """
    Serve index.html if available; otherwise return basic JSON metadata 
    about Local LLM Studio.
    """
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    
    if os.path.exists(index_path):
        return FileResponse(index_path)

    return JSONResponse({
        "name": APP_NAME,
        "version": APP_VERSION,
        "status": "running",
        "mode": "offline-first",
        "project": "Africa Deep Tech Laptop LLM Challenge 2026",
    })