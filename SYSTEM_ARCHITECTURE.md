"""
=========================================================
Africa Offline AI Studio

Ollama API Connector

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Robust HTTP client connector communicating with local Ollama
instances for offline inference generation with extended
timeout thresholds and keep-alive caching.
=========================================================
"""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional
import requests
...

# 🏗️ Local LLM Studio
# System Architecture

**Project:** Local LLM Studio

**Version:** 6.5.0

**Author:** Habib Aliyu Yunus

**Competition:** Africa Deep Tech Laptop LLM Challenge 2026

---

# Overview

Local LLM Studio follows a modular, layered architecture designed for reliability, maintainability, scalability, and complete offline execution.

The architecture separates the application into independent layers that communicate through clearly defined interfaces.

The major layers are:

- Presentation Layer
- Application Layer
- AI Processing Layer
- Retrieval Layer
- Data Layer

This design allows future enhancements without affecting existing components.

---

# High-Level Architecture

```text
                    USER

                      │

          ┌──────────────────────┐
          │     Web Browser       │
          └──────────────────────┘

                      │

        HTML • CSS • JavaScript UI

                      │

          REST API Requests (HTTP)

                      │

        ┌──────────────────────────┐
        │      FastAPI Server      │
        └──────────────────────────┘

                      │

        ┌──────────────────────────┐
        │     Chat Controller      │
        └──────────────────────────┘

                      │

      ┌───────────────┴────────────────┐

 Retrieval Engine                 AI Engine

      │                              │

 FAISS Vector DB              TinyLlama Model

      │                              │

      └───────────────┬────────────────┘

                      │

             Final AI Response

                      │

              Browser Interface
```

---

# Complete Software Architecture

```text
Laptop-LLM-Project

│

├── frontend
│
│   ├── index.html
│   ├── css
│   ├── js
│   ├── assets
│   └── controllers
│
├── backend
│
│   ├── main.py
│   ├── services
│   ├── rag
│   ├── uploads
│   ├── models
│   └── vector_store
│
├── llm_models
│
├── requirements.txt
│
├── README.md
│
├── REPORT.md
│
├── SYSTEM_ARCHITECTURE.md
│
└── LICENSE
```

---

# Layered Architecture

## 1. Presentation Layer

Responsible for all user interaction.

### Technologies

- HTML5
- CSS3
- JavaScript

Responsibilities

- Dashboard
- Chat Interface
- Learning Workspace
- Upload Interface
- Voice Controls
- Theme Management

---

## 2. Application Layer

Built using FastAPI.

Responsibilities

- API routing
- Request validation
- Document management
- Chat requests
- AI orchestration
- Error handling

Major Files

```
main.py

chat_service.py

backendController.js
```

---

## 3. AI Layer

Responsible for natural language generation.

Current Model

TinyLlama

Responsibilities

- Prompt processing
- Context integration
- Response generation

Future Support

- Phi
- Gemma
- Mistral
- Llama 3
- DeepSeek

---

## 4. Retrieval Layer

Implements Retrieval-Augmented Generation (RAG).

Workflow

```
Document

↓

Parser

↓

Chunker

↓

Embeddings

↓

FAISS Index

↓

Semantic Search

↓

Relevant Context

↓

LLM
```

Responsibilities

- Text extraction
- Chunk generation
- Embedding creation
- Semantic similarity search

---

# Retrieval Pipeline

```text
PDF

↓

Extract Text

↓

Split into Chunks

↓

Sentence Embeddings

↓

FAISS Vector Index

↓

Store Locally

↓

Search Similar Chunks

↓

Inject Context

↓

TinyLlama

↓

Answer
```

---

# Chat Processing Pipeline

```text
User Prompt

↓

Frontend

↓

FastAPI

↓

Chat Service

↓

Retrieve Context

↓

Combine Prompt

↓

TinyLlama

↓

Generate Response

↓

Browser
```

---

# Document Processing Pipeline

Supported Formats

- TXT
- PDF
- DOCX
- CSV
- JSON
- Markdown
- PNG
- JPG

Workflow

```text
Upload File

↓

Parser

↓

OCR (Images)

↓

Text Extraction

↓

Chunking

↓

Embedding

↓

FAISS

↓

Knowledge Base
```

---

# Frontend Modules

## Dashboard

Displays

- Backend status
- Storage usage
- Indexed documents
- AI model
- Learning mode

---

## Chat

Responsible for

- Prompt input
- Response rendering
- Markdown formatting
- Conversation history

---

## Learning Mode

Provides

- AI-generated lessons
- Practice questions
- Explanations

---

## Documents

Handles

- Upload
- Delete
- Index
- Search

---

## Voice

Responsible for

- Speech Recognition
- Text-to-Speech

---

# Backend Modules

## main.py

Application entry point.

Responsibilities

- API routes
- Static file serving
- Status monitoring

---

## chat_service.py

Responsible for

- Prompt construction
- Context retrieval
- LLM communication

---

## parser.py

Extracts readable text.

Supports

- PDF
- DOCX
- TXT

---

## chunker.py

Splits documents into semantic chunks.

---

## vector_store.py

Stores embeddings inside FAISS.

Supports

- Index creation
- Search
- Persistence

---

# REST API Architecture

```text
GET

/api/status

Backend heartbeat

---------------------------------

POST

/api/documents/upload

Upload document

---------------------------------

GET

/api/documents

List documents

---------------------------------

DELETE

/api/documents/{filename}

Delete document

---------------------------------

GET

/chat/ask

Generate response

---------------------------------

POST

/api/generate

LLM inference
```

---

# Data Flow

```text
User

↓

Browser

↓

Frontend Controller

↓

FastAPI

↓

Chat Service

↓

FAISS Search

↓

TinyLlama

↓

Answer

↓

Frontend

↓

User
```

---

# Security Architecture

The application never sends user data to external servers.

Security Features

- Local processing
- Offline inference
- No cloud APIs
- Local vector storage
- Local documents
- No telemetry

---

# Offline Architecture

Unlike cloud AI systems,

Local LLM Studio performs

- inference
- indexing
- search
- retrieval
- storage

entirely on the user's laptop.

No internet connection is required.

---

# Scalability

Future improvements include

- Multi-model selection
- GPU acceleration
- Desktop installer
- Android companion
- Plugin architecture
- Multi-user workspace
- AI memory
- Agent workflow

---

# Performance

Optimized for

- 8 GB RAM
- SSD Storage
- Multi-core CPU

Performance Goals

- Fast startup
- Low latency
- Efficient memory usage
- Offline execution

---

# Software Design Principles

The project follows

- Separation of Concerns
- Modular Programming
- Layered Architecture
- Reusable Components
- RESTful APIs
- Maintainable Code
- Offline-First Design

---

# Technology Stack

## Frontend

- HTML5
- CSS3
- JavaScript

---

## Backend

- Python
- FastAPI
- Uvicorn

---

## AI

- TinyLlama
- Sentence Transformers

---

## Retrieval

- FAISS

---

## Storage

- Local Storage API
- Local File System

---

## Version Control

- Git
- GitHub

---

# Architecture Summary

The architecture demonstrates a professional offline AI system that combines

- Modern Web Development
- FastAPI Backend
- Local Language Models
- Retrieval-Augmented Generation
- Vector Databases

into a unified platform capable of delivering intelligent assistance completely offline.

---

**Prepared By**

**Habib Aliyu Yunus**

Software Engineer

Africa Deep Tech Laptop LLM Challenge 2026

Version 6.5.0