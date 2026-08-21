"""
========================================================
Local LLM Studio
Offline AI Workspace for Africa

LLM Engine
Author: Habib Aliyu Yunus
Competition:
Africa Deep Tech Laptop LLM Challenge 2026
========================================================
"""

import os
import logging
import requests
from typing import Dict, Any, Generator, Optional

logger = logging.getLogger("LocalLLMStudio")

# =====================================================
# Configuration
# =====================================================

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
DEFAULT_MODEL = os.getenv("OLLAMA_MODEL", "qwen2-math:latest")
REQUEST_TIMEOUT = 300


class LLMEngineError(Exception):
    """Custom exception for LLMEngine wrapper errors."""
    pass


class LLMEngine:
    """
    Production wrapper for communicating with the local
    Ollama inference engine.
    """

    def __init__(self):
        self.host = OLLAMA_HOST
        self.model = DEFAULT_MODEL

    # -------------------------------------------------
    # Backend Health Check
    # -------------------------------------------------

    def health(self) -> bool:
        """Checks if the Ollama service is reachable and responsive."""
        try:
            response = requests.get(
                f"{self.host}/api/tags",
                timeout=10
            )
            return response.status_code == 200
        except requests.RequestException:
            logger.warning("Health check failed: Ollama service is unreachable.")
            return False

    # -------------------------------------------------
    # Generate Response
    # -------------------------------------------------

    def generate(
        self,
        prompt: str,
        system_prompt: str = "",
        stream: bool = False,
        temperature: float = 0.2,
        top_p: float = 0.9,
        num_predict: int = 1024
    ) -> Any:
        """
        Generates a response from the local LLM.
        
        If stream=True, returns a Generator yielding chunks.
        If stream=False, returns the complete native Ollama response dictionary.
        """
        payload = {
            "model": self.model,
            "prompt": prompt,
            "system": system_prompt,
            "stream": stream,
            "options": {
                "temperature": temperature,
                "top_p": top_p,
                "num_predict": num_predict
            }
        }

        try:
            response = requests.post(
                f"{self.host}/api/generate",
                json=payload,
                timeout=REQUEST_TIMEOUT,
                stream=stream
            )
            response.raise_for_status()

            if stream:
                return self._stream_response(response)
            
            return response.json()

        except requests.exceptions.RequestException as e:
            logger.exception("Local Engine request failed.")
            raise LLMEngineError(f"Failed to communicate with local LLM: {e}")

    def _stream_response(self, response: requests.Response) -> Generator[Dict[str, Any], None, None]:
        """Helper to stream JSON lines cleanly from the response."""
        for line in response.iter_lines():
            if line:
                try:
                    yield requests.structures.CaseInsensitiveDict(response.json()) 
                    # Or simply parse the raw line text:
                    import json
                    yield json.loads(line.decode('utf-8'))
                except (ValueError, json.JSONDecodeError) as e:
                    logger.error(f"Failed to parse stream line: {e}")

    # -------------------------------------------------
    # Model Management
    # -------------------------------------------------

    def set_model(self, model_name: str) -> None:
        """Sets the active model for subsequent generation requests."""
        if not model_name or not isinstance(model_name, str):
            raise ValueError("Model name must be a non-empty string.")
        self.model = model_name

    def get_model(self) -> str:
        """Returns the currently active model name."""
        return self.model


# Global Instance Initialization
llm = LLMEngine()