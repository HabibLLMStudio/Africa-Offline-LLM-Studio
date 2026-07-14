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