"""
==========================================================
Local LLM Studio — FastAPI Router & Endpoint Handlers

Author: Habib Aliyu Yunus
Description: APIRouter handling symbolic math interceptors
             and Ollama fallback logic.
==========================================================
"""

import re
from typing import Any, Dict
import httpx
from fastapi import APIRouter, HTTPException

from models.schemas import ChatPayload, StatusResponse
from math_engine.math_router import math_router

router = APIRouter(prefix="/api", tags=["Chat & System"])

OLLAMA_API_URL = "http://127.0.0.1:11434/api/generate"

DEFAULT_SYSTEM_PROMPT = (
    "You are Local LLM Studio. You are a concise, high-precision academic AI assistant.\n\n"
    "Formatting Rules for Math & Equations:\n"
    "1. NEVER use round parentheses ( ... ) or brackets [ ... ] to enclose math formulas.\n"
    "2. ALWAYS use standard inline math delimiters: $equation$\n"
    "3. ALWAYS use standard display block math delimiters: $$equation$$\n"
    "4. Avoid long-winded conversational intros.\n"
    "5. State the method briefly, output the step-by-step LaTeX math, and display the final boxed answer."
)


def clean_latex_delimiters(text: str) -> str:
    """Normalizes non-standard LaTeX delimiters and matrix formatting."""
    if not text:
        return text

    # 1. Fix single backslashes in bmatrix environments (\ -> \\)
    text = re.sub(
        r'(\\begin\{bmatrix\}.*?\\end\{bmatrix\})', 
        lambda m: m.group(1).replace(' \\ ', ' \\\\ ').replace('\n\\ ', '\n\\\\ '), 
        text, 
        flags=re.DOTALL
    )

    # 2. Convert standard bracket delimiters \[ ... \] -> $$ ... $$
    text = re.sub(r"\\\[(.*?)\\\]", r"$$\1$$", text, flags=re.DOTALL)

    # 3. Convert parenthetical delimiters \( ... \) -> $ ... $
    text = re.sub(r"\\\((.*?)\\\)", r"$\1$", text, flags=re.DOTALL)

    # 4. Convert standalone raw square bracket lines [ math ] -> $$ math $$
    text = re.sub(r"(?m)^\s*\[\s*([^\[\]\n]+?)\s*\]\s*$", r"$$\1$$", text)

    return text


@router.get("/status", response_model=StatusResponse)
async def get_status():
    """Returns the current server health and engine status."""
    return StatusResponse(
        status="online", 
        engine="Local LLM Studio Hybrid Backend"
    )


@router.post("/chat")
async def chat_handler(payload: ChatPayload):
    """Primary chat route: Intercepts math queries or delegates to Ollama."""
    user_prompt = payload.prompt

    # STEP 1: Intercept and solve via SymPy Engine if identified as math
    if math_router.is_math_question(user_prompt):
        route_response = math_router.route_and_solve(user_prompt)

        if route_response["handled"] and route_response["result"]["success"]:
            formatted_text = route_response["result"].get("formatted_explanation")
            
            # Fallback if specific engine output is minimal
            if not formatted_text:
                sol = route_response["result"].get("solution", "")
                formatted_text = f"$$\\text{{Result}} = {sol}$$"

            cleaned_text = clean_latex_delimiters(formatted_text)
            return {"source": "sympy", "response": cleaned_text}

    # STEP 2: Fallback to Local Ollama LLM
    system_prompt = payload.system or DEFAULT_SYSTEM_PROMPT
    ollama_request = {
        "model": payload.model,
        "prompt": user_prompt,
        "system": system_prompt,
        "options": payload.options,
        "stream": False,
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                OLLAMA_API_URL, json=ollama_request, timeout=60.0
            )
            if response.status_code == 200:
                data = response.json()
                raw_llm_response = data.get("response", "")
                data["response"] = clean_latex_delimiters(raw_llm_response)
                data["source"] = "ollama"
                return data
            else:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Local LLM Error: {response.text}",
                )
        except httpx.RequestError as exc:
            raise HTTPException(
                status_code=503,
                detail=f"Unable to reach local Ollama backend at {OLLAMA_API_URL}: {exc}",
            )