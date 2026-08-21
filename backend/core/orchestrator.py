"""
============================================================
Africa Offline LLM Studio
Central AI Orchestrator
============================================================

Module:
    backend/core/orchestrator.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026
"""

from __future__ import annotations

import logging
from typing import Any, Mapping

from backend.core.router import detect_route
from backend.llm.ollama_connector import ollama
from backend.models.responses import (
    error_response,
    success_response,
)
from backend.programming_engine.programming_router import (
    process_programming_query,
)

logger = logging.getLogger("LocalLLMStudio.Orchestrator")


class Orchestrator:
    ENGINE_NAME = "orchestrator"
    ENGINE_VERSION = "2.0.0"
    DEFAULT_MODEL = "llama3.2:1b"

    PROGRAMMING_ROUTE = "programming"
    MATH_ROUTE = "math"
    GENERAL_ROUTE = "general"

    # Mapping across all 6 core studio engines
    MODEL_MAP = {
        # Programming Engine
        "programming": "qwen2.5-coder:1.5b",
        "code": "qwen2.5-coder:1.5b",
        # Mathematics Engine
        "math": "qwen2-math:1.5b",
        "mathematics": "qwen2-math:1.5b",
        "maths": "qwen2-math:1.5b",
        # Tutor Engine
        "education": "llama3.2:1b",
        "tutor": "llama3.2:1b",
        "tutoring": "llama3.2:1b",
        # Language Engine
        "language": "llama3.2:1b",
        "grammar": "llama3.2:1b",
        # African Languages Translation Engine
        "translation": "llama3.2:1b",
        "african_languages": "llama3.2:1b",
        # General Q&A / RAG Engine
        "general": "llama3.2:1b",
        "rag": "llama3.2:1b",
    }

    def __init__(
        self,
        llm: Any = ollama,
        programming_router: Any = None,
    ) -> None:
        self.llm = llm
        self.programming_router = programming_router

        logger.info(
            "Orchestrator initialized: engine=%s version=%s",
            self.ENGINE_NAME,
            self.ENGINE_VERSION,
        )

    def process(
        self,
        message: str,
        model: str | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        validation_error = self._validate_message(message)
        if validation_error is not None:
            return validation_error

        cleaned_message = message.strip()

        try:
            route = self._detect_route(cleaned_message)
        except Exception as exc:
            logger.exception("Central route detection failed.")
            return self._error(
                "The request-routing system failed while analyzing the request.",
                error_type=type(exc).__name__,
            )

        selected_model = self._resolve_model(model, route)

        logger.info(
            "Orchestrator processing request: route=%s model=%s",
            route,
            selected_model,
        )

        if self._is_programming_route(route):
            return self._process_programming(
                message=cleaned_message,
                model=selected_model,
                **kwargs,
            )

        return self._process_general(
            message=cleaned_message,
            model=selected_model,
            route=route,
            **kwargs,
        )

    def _validate_message(self, message: Any) -> dict[str, Any] | None:
        if message is None or not isinstance(message, str) or not message.strip():
            return self._error("Please enter a message.")
        return None

    def _resolve_model(self, model: str | None, route: str) -> str:
        if model and str(model).strip():
            return str(model).strip()

        return self.MODEL_MAP.get(route, self.DEFAULT_MODEL)

    @staticmethod
    def _detect_route(message: str) -> str:
        route = detect_route(message)
        if route is None:
            return "general"
        normalized_route = str(route).strip().lower()
        return normalized_route if normalized_route else "general"

    @classmethod
    def _is_programming_route(cls, route: str) -> bool:
        return route in (cls.PROGRAMMING_ROUTE, "code")

    def _process_programming(
        self,
        message: str,
        model: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        logger.info("Delegating request to Programming Router.")

        try:
            programming_result = self._call_programming_router(message, **kwargs)
        except Exception as exc:
            logger.exception("Programming Router failed.")
            return self._generate_with_ollama(
                message=message,
                model=model,
                route=self.PROGRAMMING_ROUTE,
                **kwargs,
            )

        if not isinstance(programming_result, dict):
            logger.error(
                "Programming Router returned invalid response type: %s",
                type(programming_result).__name__,
            )
            return self._generate_with_ollama(
                message=message,
                model=model,
                route=self.PROGRAMMING_ROUTE,
                **kwargs,
            )

        status = programming_result.get("status")

        if status in ("ready_for_llm", "success"):
            prompt = (
                programming_result.get("formatted_prompt")
                or programming_result.get("prompt")
            )

            if isinstance(prompt, str) and prompt.strip():
                response = self._generate_with_ollama(
                    message=prompt,
                    model=model,
                    route=self.PROGRAMMING_ROUTE,
                    **kwargs,
                )
                return self._attach_programming_metadata(
                    response=response,
                    programming_result=programming_result,
                    original_message=message,
                )

            logger.warning(
                "Programming Router reported success/ready without a valid prompt."
            )

        if status == "fallback_to_llm":
            logger.info(
                "Programming Router requested general LLM fallback: reason=%s",
                programming_result.get("fallback_reason"),
            )

        response = self._generate_with_ollama(
            message=message,
            model=model,
            route=self.PROGRAMMING_ROUTE,
            **kwargs,
        )
        return self._attach_programming_metadata(
            response=response,
            programming_result=programming_result,
            original_message=message,
        )

    def _call_programming_router(
        self,
        message: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        router = self.programming_router

        if router is None:
            return process_programming_query(message, **kwargs)

        if callable(router):
            result = router(message, **kwargs)
            if not isinstance(result, dict):
                raise TypeError("Programming router callable must return a dictionary.")
            return result

        route_query = getattr(router, "route_query", None) or getattr(
            router, "process", None
        )
        if callable(route_query):
            result = route_query(message, **kwargs)
            if not isinstance(result, dict):
                raise TypeError("ProgrammingRouter method must return a dictionary.")
            return result

        raise TypeError("Invalid programming router implementation.")

    @staticmethod
    def _attach_programming_metadata(
        response: dict[str, Any],
        programming_result: Mapping[str, Any],
        original_message: str,
    ) -> dict[str, Any]:
        enriched = dict(response)
        enriched["programming"] = {
            "is_programming": True,
            "language": programming_result.get("language"),
            "operation": programming_result.get("operation"),
            "handler": programming_result.get("handler"),
            "prepared": True if programming_result.get("formatted_prompt") else False,
            "handled_by_specialized_handler": programming_result.get("handled", True),
            "fallback_reason": programming_result.get("fallback_reason"),
        }
        enriched.setdefault("original_request", original_message)
        return enriched

    def _process_general(
        self,
        message: str,
        model: str,
        route: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        return self._generate_with_ollama(
            message=message,
            model=model,
            route=route,
            **kwargs,
        )

    def _generate_with_ollama(
        self,
        message: str,
        model: str,
        route: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        if self.llm is None:
            return self._error(
                "The local LLM connector is not configured.",
                source="ollama",
                engine="general",
                route=route,
                model=model,
            )

        generate_method = getattr(self.llm, "generate", None)
        if not callable(generate_method):
            return self._error(
                "The configured local LLM connector does not support text generation.",
                source="ollama",
                engine="general",
                route=route,
                model=model,
            )

        generation_kwargs = dict(kwargs)
        system_prompt = generation_kwargs.pop("system", None)

        try:
            connector_kwargs: dict[str, Any] = {
                "prompt": message,
                "model": model,
            }
            if system_prompt is not None:
                connector_kwargs["system"] = system_prompt
            connector_kwargs.update(generation_kwargs)

            result = generate_method(**connector_kwargs)
        except Exception as exc:
            logger.exception("Unexpected local LLM processing error.")
            return self._error(
                "An unexpected error occurred while communicating with the local model.",
                source="ollama",
                engine="general",
                route=route,
                model=model,
                error_type=type(exc).__name__,
            )

        if not isinstance(result, dict):
            return self._error(
                "The local LLM connector returned an invalid response.",
                source="ollama",
                engine="general",
                route=route,
                model=model,
            )

        status = result.get("status")
        if status != "success":
            connector_message = (
                result.get("response")
                or result.get("message")
                or "The local model failed to generate a response."
            )
            return self._error(
                str(connector_message),
                source="ollama",
                engine="general",
                route=route,
                model=model,
            )

        response_text = str(result.get("response", "")).strip()
        if not response_text:
            return self._error(
                "The local model returned an empty response.",
                source="ollama",
                engine="general",
                route=route,
                model=model,
            )

        return success_response(
            response=response_text,
            source="ollama",
            engine="general",
            route=route,
            model=model,
            orchestrator=self.ENGINE_NAME,
            orchestrator_version=self.ENGINE_VERSION,
        )

    def _error(
        self,
        message: str,
        source: str | None = None,
        engine: str | None = None,
        **extra: Any,
    ) -> dict[str, Any]:
        return error_response(
            message=message,
            source=source or self.ENGINE_NAME,
            engine=engine or self.ENGINE_NAME,
            orchestrator=extra.pop("orchestrator", self.ENGINE_NAME),
            orchestrator_version=extra.pop("orchestrator_version", self.ENGINE_VERSION),
            **extra,
        )


orchestrator = Orchestrator()
process_request = orchestrator.process
process = process_request

__all__ = ["Orchestrator", "orchestrator", "process_request", "process"]
