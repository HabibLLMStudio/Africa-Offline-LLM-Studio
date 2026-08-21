"""
=========================================================
Local LLM Studio - Core Chat Service Orchestrator
Offline AI Workspace

Author: Habib Aliyu Yunus
=========================================================
"""

import logging
import requests
from typing import Any, Dict

print("========== CHAT SERVICE LOADED ==========")
print(__file__)
print("=========================================")

# Resilient dual-path import for Math Engine
try:
    from math_engine.math_router import process_math_query
except ImportError:
    try:
        from backend.math_engine.math_router import process_math_query
    except ImportError:
        process_math_query = None

logger = logging.getLogger("LocalLLMStudio.ChatService")


class ChatService:
    """
    Main orchestration service.

    Pipeline:
        User Query
             │
             ▼
      SymPy Math Engine
             │
     solved? │ yes
             ▼
         Return Answer
             │
            no
             ▼
      Ollama Local LLM
    """

    def __init__(
        self,
        ollama_url: str = "http://127.0.0.1:11434",
        default_model: str = "llama3",
    ):
        self.ollama_url = ollama_url.rstrip("/")
        self.default_model = default_model

    def process_message(self, user_query: str, **kwargs) -> Dict[str, Any]:

        cleaned_query = user_query.strip() if user_query else ""

        if not cleaned_query:
            return {
                "status": "error",
                "response": "Please enter a valid message.",
                "source": "system",
            }

        # =====================================================
        # STEP 1 — Math Engine
        # =====================================================
        if process_math_query is not None:

            try:

                math_result = process_math_query(cleaned_query)

                print("\n========== CHAT SERVICE ==========")
                print(math_result)
                print("=================================\n")

                if (
                    math_result.get("handled_by_sympy")
                    and math_result.get("status") == "success"
                ):

                    logger.info("Solved by SymPy.")

                    return {
                        "status": "success",
                        "response": (
                            math_result.get("solution")
                            or math_result.get("answer")
                            or math_result.get("result")
                        ),
                        "handled_by_sympy": True,
                        "source": "sympy_engine",
                        "raw_result": math_result,
                    }

                logger.info("Math engine could not solve. Using Ollama.")

            except Exception as e:

                logger.error(
                    f"Math Engine Error: {e}",
                    exc_info=True,
                )

        # =====================================================
        # STEP 2 — Ollama
        # =====================================================
        return self._generate_ollama_response(
            cleaned_query,
            **kwargs,
        )

    def _generate_ollama_response(
        self,
        prompt: str,
        **kwargs,
    ) -> Dict[str, Any]:

        model = kwargs.get(
            "model",
            self.default_model,
        )

        endpoint = f"{self.ollama_url}/api/generate"

        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
        }

        try:

            response = requests.post(
                endpoint,
                json=payload,
                timeout=120,
            )

            response.raise_for_status()

            data = response.json()

            llm_response = data.get(
                "response",
                "",
            ).strip()

            if not llm_response:

                return {
                    "status": "error",
                    "response": "Empty response received from Ollama.",
                    "handled_by_sympy": False,
                    "source": "ollama",
                }

            return {
                "status": "success",
                "response": llm_response,
                "handled_by_sympy": False,
                "source": "ollama",
                "model": model,
            }

        except requests.exceptions.ConnectionError:

            return {
                "status": "error",
                "response": "Cannot connect to Ollama. Ensure 'ollama serve' is running.",
                "handled_by_sympy": False,
                "source": "ollama",
            }

        except requests.exceptions.Timeout:

            return {
                "status": "error",
                "response": "Request timed out while waiting for Ollama response.",
                "handled_by_sympy": False,
                "source": "ollama",
            }

        except Exception as e:

            logger.exception(e)

            return {
                "status": "error",
                "response": str(e),
                "handled_by_sympy": False,
                "source": "ollama",
            }


chat_service = ChatService()