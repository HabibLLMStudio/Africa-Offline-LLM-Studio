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

logger = logging.getLogger("LocalLLMStudio.OllamaConnector")


class OllamaConnector:
    """
    Manages connections and generation calls to the local Ollama server.
    """

    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        timeout: float = 300.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = max(30.0, float(timeout))

    def generate(
        self,
        prompt: str,
        model: str = "llama3.2:1b",
        system: Optional[str] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Sends a generation request to the local Ollama instance.
        """
        endpoint = f"{self.base_url}/api/generate"

        # Allow per-request timeout override if passed via kwargs
        request_timeout = float(kwargs.pop("timeout", self.timeout))

        payload: Dict[str, Any] = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "keep_alive": "10m",  # Retains model in RAM to prevent unload-load delay
        }

        if system:
            payload["system"] = system

        options = kwargs.get("options", {})
        if options:
            payload["options"] = options

        try:
            logger.debug(
                f"Sending request to Ollama model '{model}' with timeout {request_timeout}s."
            )
            response = requests.post(
                endpoint,
                json=payload,
                timeout=request_timeout,
            )

            if response.status_code == 200:
                data = response.json()
                return {
                    "status": "success",
                    "response": data.get("response", ""),
                    "model": model,
                    "done": data.get("done", True),
                }
            else:
                error_message = (
                    f"Ollama returned HTTP {response.status_code}: {response.text}"
                )
                logger.error(error_message)
                return {
                    "status": "error",
                    "message": error_message,
                    "model": model,
                }

        except requests.exceptions.Timeout:
            logger.error(
                f"Ollama generation timed out after {request_timeout}s for model {model}."
            )
            return {
                "status": "error",
                "message": f"Request timed out after {request_timeout} seconds.",
                "model": model,
            }

        except Exception as exc:
            logger.exception("Error during Ollama generation pipeline communication.")
            return {
                "status": "error",
                "message": str(exc),
                "model": model,
            }


# Singleton instance for application-wide access
ollama = OllamaConnector()