"""
========================================================
LOCAL LLM STUDIO
Offline AI Workspace for Africa

Author:
Habib Aliyu Yunus

Competition:
Africa Deep Tech Laptop LLM Challenge 2026
========================================================
"""

import os
import shutil
import logging
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any
import httpx

from rag.parser import extract_text
from rag.chunker import chunk_text
from rag.vector_store import vector_store
from services.chat_service import chat_service

# Initialize logging for a cleaner, production-grade tracking instead of print statements
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("LocalLLMStudio")

app = FastAPI(
    title="Local LLM Studio",
    description="Offline AI Workspace API for Africa Deep Tech Laptop LLM Challenge 2026",
    version="1.0.0"
)

# -------------------------------------------------------
# CORS Middleware
# -------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    """
    Interceptions data structure anomalies dynamically to prevent 422 crash loops.
    """
    logger.error(f"Incoming payload structure mismatch: {str(exc)}")
    return JSONResponse(
        status_code=400,
        content={
            "status": "error",
            "message": "The workspace intercepted a malformed data layout request.",
            "details": exc.errors()
        }
    )
# -------------------------------------------------------
# Data Schemas
# -------------------------------------------------------
class GenerateRequest(BaseModel):
    model: str
    prompt: str
    stream: bool = False
    options: Optional[Dict[str, Any]] = None

# -------------------------------------------------------
# Configuration
# -------------------------------------------------------
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# -------------------------------------------------------
# Endpoints
# -------------------------------------------------------

@app.get("/", tags=["General"])
def home():
    return {
        "message": "Local LLM Studio Backend Running",
        "model": "TinyLlama",
        "status": "online"
    }


@app.get("/ask", tags=["Chat"])
@app.get("/chat/ask", tags=["Chat"])
def ask(question: str):
    if not question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    return chat_service.ask(question)


@app.post("/upload", tags=["Document Management"])
async def upload_document(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Invalid file profile.")

    # Securely build the save path
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)

    try:
        # Save uploaded file
        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
    except Exception as e:
        logger.error(f"Failed to save file: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to save uploaded file.")

    try:
        # 1. Extract text
        text = extract_text(filepath)
        logger.info(f"Text extraction completed for {file.filename}. Preview: {text[:200]}...")

        # 2. Split into chunks
        chunks = chunk_text(text)
        logger.info(f"Document split into {len(chunks)} chunks.")

        if not chunks:
            raise HTTPException(status_code=400, detail="No readable text could be extracted from this file.")

        # 3. Save chunks into vector database
        vector_store.add_document(file.filename, chunks)
        logger.info(f"Successfully indexed {file.filename} into vector store.")

        return {
            "status": "success",
            "filename": file.filename,
            "chunks": len(chunks),
            "message": "Document uploaded and indexed successfully."
        }

    except Exception as e:
        logger.error(f"Error processing document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error indexing document: {str(e)}")


@app.post("/api/generate", tags=["Core Generator"])
async def proxy_generate_to_ollama(payload: GenerateRequest):
    """
    Offline Generator Proxy Hook 
    Forwards prompt formatting contexts down directly to running Ollama edge weight loops.
    """
    ollama_url = "http://localhost:11434/api/generate"
    request_data = payload.model_dump()
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                ollama_url,
                json=request_data,
                timeout=120.0  # Safe window limits preventing cutoff drops for heavy quiz structures
            )
            
            if response.status_code != 200:
                logger.error(f"Ollama returned an unexpected status code: {response.status_code}")
                raise HTTPException(status_code=500, detail="Local LLM engine encountered a runtime failure.")
                
            return response.json()
            
    except httpx.RequestError as exc:
        logger.error(f"Network exception connecting to local engine loops: {str(exc)}")
        raise HTTPException(
            status_code=503, 
            detail="Cannot connect to local offline engine. Ensure Ollama service is active on port 11434."
        )