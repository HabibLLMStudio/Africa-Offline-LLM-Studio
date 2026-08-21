from __future__ import annotations

import inspect
import logging
import re
from typing import Any, Callable, Dict, List, Optional, Protocol, Tuple, TypeAlias, runtime_checkable


# ============================================================
# LOGGER
# ============================================================

logger = logging.getLogger("LocalLLMStudio.ProgrammingRouter")


# ============================================================
# TYPE DEFINITIONS
# ============================================================

@runtime_checkable
class ProgrammingHandlerProtocol(Protocol):
    """
    Formal callable interface required by programming handlers.

    Canonical interface:

        handler(
            question=str,
            language=Optional[str],
            **kwargs,
        ) -> Any
    """

    def __call__(
        self,
        question: str,
        language: Optional[str] = None,
        **kwargs: Any,
    ) -> Any:
        ...


ProgrammingHandler: TypeAlias = Callable[..., Any]


# ============================================================
# SUPPORTED OPERATIONS
# ============================================================

SUPPORTED_OPERATIONS: Tuple[str, ...] = (
    "generate",
    "explain",
    "debug",
    "review",
)


# Higher value = higher priority when detection scores tie.
OPERATION_PRIORITIES: Dict[str, int] = {
    "debug": 4,
    "review": 3,
    "explain": 2,
    "generate": 1,
}


# ============================================================
# CANONICAL LANGUAGE MAPPINGS
# ============================================================

CANONICAL_LANGUAGE_MAP: Dict[str, str] = {
    "py": "python",
    "python": "python",
    "js": "javascript",
    "javascript": "javascript",
    "ts": "typescript",
    "typescript": "typescript",
    "java": "java",
    "c": "c",
    "cpp": "c++",
    "c++": "c++",
    "cplusplus": "c++",
    "c#": "c#",
    "csharp": "c#",
    "go": "go",
    "golang": "go",
    "rust": "rust",
    "php": "php",
    "ruby": "ruby",
    "kotlin": "kotlin",
    "swift": "swift",
    "sql": "sql",
    "html": "html",
    "css": "css",
    "bash": "bash",
    "sh": "bash",
    "shell": "bash",
}


# ============================================================
# HANDLER METADATA
# ============================================================

HANDLER_NAMES: Dict[str, str] = {
    "generate": "programming_generate_handler",
    "explain": "programming_explain_handler",
    "debug": "programming_debug_handler",
    "review": "programming_review_handler",
}


# ============================================================
# HANDLER IMPORTS
# ============================================================

if __package__:
    from .handlers.generate_handler import (
        generate as programming_generate_handler,
    )
    from .handlers.explain_handler import (
        explain as programming_explain_handler,
    )
    from .handlers.debug_handler import (
        debug as programming_debug_handler,
    )
    from .handlers.review_handler import (
        review as programming_review_handler,
    )
else:
    from programming_engine.handlers.generate_handler import (
        generate as programming_generate_handler,
    )
    from programming_engine.handlers.explain_handler import (
        explain as programming_explain_handler,
    )
    from programming_engine.handlers.debug_handler import (
        debug as programming_debug_handler,
    )
    from programming_engine.handlers.review_handler import (
        review as programming_review_handler,
    )


# ============================================================
# LANGUAGE DETECTOR
# ============================================================

if __package__:
    from .language_detector import detect_language
else:
    from programming_engine.language_detector import detect_language


# ============================================================
# DEFAULT HANDLERS
# ============================================================

DEFAULT_HANDLERS: Dict[str, ProgrammingHandler] = {
    "generate": programming_generate_handler,
    "explain": programming_explain_handler,
    "debug": programming_debug_handler,
    "review": programming_review_handler,
}


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def normalize_language_name(
    language: Optional[str],
) -> Optional[str]:
    """
    Normalize a programming language name.
    """
    if language is None:
        return None

    cleaned = str(language).strip().lower()

    if not cleaned:
        return None

    return CANONICAL_LANGUAGE_MAP.get(cleaned, cleaned)


def normalize_operation(
    operation: Optional[str],
) -> Optional[str]:
    """
    Normalize a programming operation name.
    """
    if operation is None:
        return None

    cleaned = str(operation).strip().lower()

    if not cleaned:
        return None

    return cleaned


def validate_handler_signature(
    handler: Callable[..., Any],
) -> bool:
    """
    Validate the canonical programming-handler interface.
    """
    if not callable(handler):
        return False

    try:
        signature = inspect.signature(handler)
    except (TypeError, ValueError):
        return False

    parameters = signature.parameters

    question_parameter = parameters.get("question")

    if question_parameter is None:
        return False

    if question_parameter.kind not in (
        inspect.Parameter.POSITIONAL_OR_KEYWORD,
        inspect.Parameter.KEYWORD_ONLY,
    ):
        return False

    language_parameter = parameters.get("language")

    accepts_kwargs = any(
        parameter.kind == inspect.Parameter.VAR_KEYWORD
        for parameter in parameters.values()
    )

    if language_parameter is None and not accepts_kwargs:
        return False

    if language_parameter is not None:
        if language_parameter.kind not in (
            inspect.Parameter.POSITIONAL_OR_KEYWORD,
            inspect.Parameter.KEYWORD_ONLY,
        ):
            return False

    return True


def _safe_handler_name(
    handler: ProgrammingHandler,
) -> str:
    """
    Return a stable human-readable handler name.
    """
    name = getattr(handler, "__name__", None)

    if name:
        return str(name)

    return handler.__class__.__name__


# ============================================================
# PROGRAMMING OPERATION DETECTOR
# ============================================================

class ProgrammingOperationDetector:
    """
    Detect the most likely programming operation.
    """

    RAW_KEYWORDS: Dict[str, Tuple[str, ...]] = {
        "debug": (
            "debug",
            "debugging",
            "fix this",
            "fix my code",
            "fix the code",
            "repair",
            "not working",
            "doesn't work",
            "does not work",
            "error",
            "errors",
            "exception",
            "traceback",
            "syntaxerror",
            "typeerror",
            "nameerror",
            "valueerror",
            "importerror",
            "modulenotfounderror",
            "runtime error",
            "why is this code",
            "why does this code",
            "why isn't this working",
            "why is this not working",
        ),
        "explain": (
            "explain",
            "explanation",
            "explain this code",
            "explain the code",
            "explain this program",
            "what does this code do",
            "what does this program do",
            "how does this code work",
            "how does this program work",
            "walk me through this code",
            "walk me through the code",
            "understand this code",
        ),
        "review": (
            "review",
            "code review",
            "review my code",
            "review this code",
            "review the code",
            "improve this code",
            "improve my code",
            "optimization",
            "optimize this code",
            "optimize my code",
            "best practice",
            "best practices",
            "refactor",
            "refactoring",
        ),
        "generate": (
            "write code",
            "write a program",
            "write a function",
            "write a script",
            "create code",
            "create a program",
            "create a function",
            "create a script",
            "generate code",
            "generate a program",
            "build a program",
            "build an application",
            "develop a program",
            "develop an application",
            "implement a function",
            "implement a program",
            "make a program",
            "make a function",
            "make a script",
        ),
    }

    _EXPLICIT_PATTERNS: Dict[
        str,
        Tuple[re.Pattern[str], ...],
    ] = {
        "debug": (
            re.compile(r"\b(?:debug|debugging|repair)\b", re.IGNORECASE),
            re.compile(r"\bfix\s+(?:this|my|the)\s+(?:code|program|script|function|error)\b", re.IGNORECASE),
            re.compile(r"\b(?:not\s+working|does\s+not\s+work|doesn't\s+work)\b", re.IGNORECASE),
            re.compile(r"\b(?:traceback|syntaxerror|typeerror|nameerror|valueerror|importerror|modulenotfounderror)\b", re.IGNORECASE),
        ),
        "explain": (
            re.compile(r"\b(?:explain|explanation)\b", re.IGNORECASE),
            re.compile(r"\bwhat\s+does\s+(?:this|the)\s+(?:code|program|function|script)\s+do\b", re.IGNORECASE),
            re.compile(r"\bhow\s+does\s+(?:this|the)\s+(?:code|program|function|script)\s+work\b", re.IGNORECASE),
            re.compile(r"\bwalk\s+me\s+through\b", re.IGNORECASE),
        ),
        "review": (
            re.compile(r"\b(?:review|refactor|refactoring)\b", re.IGNORECASE),
            re.compile(r"\b(?:best\s+practices?|optimization|optimize)\b", re.IGNORECASE),
        ),
        "generate": (
            re.compile(r"\b(?:write|create|generate|build|develop|implement)\b", re.IGNORECASE),
            re.compile(r"\b(?:make|create|write|build)\s+(?:a\s+)?(?:program|function|script|application|class)\b", re.IGNORECASE),
        ),
    }

    _DEBUG_SIGNATURES: Tuple[Tuple[str, re.Pattern[str]], ...] = (
        ("python_traceback", re.compile(r"Traceback\s+\(most\s+recent\s+call\s+last\)", re.IGNORECASE)),
        ("python_error", re.compile(r"\b(?:SyntaxError|TypeError|NameError|ValueError|ImportError|ModuleNotFoundError)\b", re.IGNORECASE)),
        ("generic_exception", re.compile(r"\b(?:exception|stack\s*trace)\b", re.IGNORECASE)),
    )

    _CODE_SIGNATURES: Tuple[re.Pattern[str], ...] = (
        re.compile(r"\bdef\s+\w+\s*\(", re.IGNORECASE),
        re.compile(r"\bclass\s+\w+\s*[\(:]", re.IGNORECASE),
        re.compile(r"\bfrom\s+\w+(?:\.\w+)*\s+import\b", re.IGNORECASE),
        re.compile(r"\bimport\s+\w+", re.IGNORECASE),
        re.compile(r"\bconsole\.log\s*\(", re.IGNORECASE),
        re.compile(r"\bfunction\s+\w+\s*\(", re.IGNORECASE),
        re.compile(r"\b(?:const|let|var)\s+\w+\s*=", re.IGNORECASE),
        re.compile(r"#include\s*<[^>]+>", re.IGNORECASE),
        re.compile(r"\bpublic\s+static\s+void\s+main\s*\(", re.IGNORECASE),
        re.compile(r"\bSELECT\b.+\bFROM\b", re.IGNORECASE),
        re.compile(r"\bINSERT\s+INTO\b", re.IGNORECASE),
        re.compile(r"\bUPDATE\b.+\bSET\b", re.IGNORECASE),
        re.compile(r"\bDELETE\s+FROM\b", re.IGNORECASE),
        re.compile(r"<html\b", re.IGNORECASE),
        re.compile(r"</?[a-zA-Z][^>]*>", re.IGNORECASE),
    )

    def __init__(self) -> None:
        self.KEYWORD_PATTERNS: Dict[str, List[Tuple[str, re.Pattern[str]]]] = {}

        for operation, keywords in self.RAW_KEYWORDS.items():
            compiled: List[Tuple[str, re.Pattern[str]]] = []
            for keyword in keywords:
                pattern = re.compile(r"\b" + re.escape(keyword) + r"\b", re.IGNORECASE)
                compiled.append((keyword, pattern))
            self.KEYWORD_PATTERNS[operation] = compiled

    def detect(self, text: Optional[str]) -> Dict[str, Any]:
        if text is None:
            return self._empty_result()

        text = str(text).strip()

        if not text:
            return self._empty_result()

        scores: Dict[str, int] = {operation: 0 for operation in SUPPORTED_OPERATIONS}
        evidence: Dict[str, List[str]] = {operation: [] for operation in SUPPORTED_OPERATIONS}

        for operation, patterns in self.KEYWORD_PATTERNS.items():
            for keyword, pattern in patterns:
                if pattern.search(text):
                    scores[operation] += 1
                    evidence[operation].append(f"keyword:{keyword}")

        for operation, patterns in self._EXPLICIT_PATTERNS.items():
            for pattern in patterns:
                match = pattern.search(text)
                if match:
                    scores[operation] += 2
                    evidence[operation].append(f"pattern:{match.group(0)}")

        for signature_name, pattern in self._DEBUG_SIGNATURES:
            if pattern.search(text):
                scores["debug"] += 5
                evidence["debug"].append(f"signature:{signature_name}")

        candidates = [op for op in SUPPORTED_OPERATIONS if scores[op] > 0]

        if not candidates:
            code_detected = any(pattern.search(text) for pattern in self._CODE_SIGNATURES)

            if code_detected:
                return {
                    "operation": "explain",
                    "confidence": 0.75,
                    "evidence": ["implicit:recognizable_code"],
                    "scores": {**scores, "explain": 1},
                }

            return self._empty_result()

        max_score = max(scores[op] for op in candidates)
        top_candidates = [op for op in candidates if scores[op] == max_score]

        best_operation = max(
            top_candidates,
            key=lambda op: OPERATION_PRIORITIES.get(op, 0),
        )

        best_score = scores[best_operation]
        total_score = sum(scores.values())

        confidence = best_score / total_score if total_score > 0 else 0.0

        return {
            "operation": best_operation,
            "confidence": round(confidence, 3),
            "evidence": evidence[best_operation],
            "scores": scores,
        }

    @staticmethod
    def _empty_result() -> Dict[str, Any]:
        return {
            "operation": None,
            "confidence": 0.0,
            "evidence": [],
            "scores": {operation: 0 for operation in SUPPORTED_OPERATIONS},
        }


# ============================================================
# PROGRAMMING ROUTER
# ============================================================

class ProgrammingRouter:
    """
    Central routing engine for programming requests.
    """

    RESERVED_HANDLER_KWARGS = frozenset({"question", "language"})

    def __init__(
        self,
        handlers: Optional[Dict[str, ProgrammingHandler]] = None,
    ) -> None:
        self.operation_detector = ProgrammingOperationDetector()
        self._dispatch_map: Dict[str, ProgrammingHandler] = dict(DEFAULT_HANDLERS)

        if handlers is not None:
            self.register_handlers(handlers)

        for operation, handler in self._dispatch_map.items():
            if not validate_handler_signature(handler):
                raise TypeError(
                    "Invalid programming handler interface: "
                    f"operation={operation!r}, handler={handler!r}"
                )

        logger.info(
            "ProgrammingRouter initialized: operations=%s",
            self.get_registered_operations(),
        )

    def register_handler(
        self,
        operation: str,
        handler: ProgrammingHandler,
    ) -> None:
        normalized_operation = normalize_operation(operation)

        if normalized_operation not in SUPPORTED_OPERATIONS:
            raise ValueError(
                f"Unsupported programming operation: {normalized_operation!r}. "
                f"Supported operations: {SUPPORTED_OPERATIONS}"
            )

        if not callable(handler):
            raise TypeError("Programming handler must be callable.")

        if not validate_handler_signature(handler):
            raise TypeError(
                "Programming handler does not conform to required interface: "
                f"operation={normalized_operation!r}, handler={handler!r}"
            )

        self._dispatch_map[normalized_operation] = handler

        logger.info(
            "Programming handler registered: operation=%s handler=%s",
            normalized_operation,
            self._handler_name(normalized_operation, handler),
        )

    def register_handlers(
        self,
        handlers: Dict[str, ProgrammingHandler],
    ) -> None:
        if not isinstance(handlers, dict):
            raise TypeError("handlers must be a dictionary.")

        for operation, handler in handlers.items():
            self.register_handler(operation, handler)

    def unregister_handler(self, operation: str) -> None:
        normalized_operation = normalize_operation(operation)

        if normalized_operation not in SUPPORTED_OPERATIONS:
            raise ValueError(
                f"Unsupported programming operation: {normalized_operation!r}. "
                f"Supported operations: {SUPPORTED_OPERATIONS}"
            )

        removed = self._dispatch_map.pop(normalized_operation, None)

        if removed is not None:
            logger.info(
                "Programming handler unregistered: operation=%s handler=%s",
                normalized_operation,
                self._handler_name(normalized_operation, removed),
            )

    def get_registered_operations(self) -> Tuple[str, ...]:
        return tuple(self._dispatch_map.keys())

    def route(
        self,
        language: Optional[str],
        operation: Optional[str],
        request: Optional[str],
        **kwargs: Any,
    ) -> Dict[str, Any]:
        if request is None:
            return self._error_response(
                message="No programming request was provided.",
                language=language,
                operation=operation,
                request=None,
            )

        request = str(request).strip()

        if not request:
            return self._error_response(
                message="Empty programming request.",
                language=language,
                operation=operation,
                request="",
            )

        reserved_kwargs = self.RESERVED_HANDLER_KWARGS & set(kwargs.keys())

        if reserved_kwargs:
            return self._error_response(
                message=f"Reserved handler arguments supplied in kwargs: {sorted(reserved_kwargs)}",
                language=language,
                operation=operation,
                request=request,
            )

        language = normalize_language_name(language)
        operation = normalize_operation(operation)

        if operation is None:
            return self._fallback_response(
                request=request,
                language=language,
                operation=None,
                reason="operation_not_detected",
            )

        if operation not in SUPPORTED_OPERATIONS:
            return self._fallback_response(
                request=request,
                language=language,
                operation=operation,
                reason="unsupported_operation",
            )

        handler = self._dispatch_map.get(operation)

        if handler is None:
            return self._fallback_response(
                request=request,
                language=language,
                operation=operation,
                reason="handler_unavailable",
            )

        handler_name = self._handler_name(operation, handler)

        if not validate_handler_signature(handler):
            logger.error(
                "Handler signature validation failed during route: operation=%s handler=%s",
                operation,
                handler_name,
            )
            return self._error_response(
                message=f"Handler for operation {operation!r} has an invalid signature.",
                language=language,
                operation=operation,
                request=request,
            )

        try:
            raw_result = handler(
                question=request,
                language=language,
                **kwargs,
            )
        except Exception as exc:
            logger.exception(
                "Programming handler exception: operation=%s handler=%s",
                operation,
                handler_name,
            )
            return self._error_response(
                message=f"Handler execution failed: {exc}",
                language=language,
                operation=operation,
                request=request,
            )

        return self._standardize_response(
            raw_result=raw_result,
            language=language,
            operation=operation,
            request=request,
            handler_name=handler_name,
        )

    def process(
        self,
        request: Optional[str],
        language: Optional[str] = None,
        operation: Optional[str] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        if request is None or not str(request).strip():
            return self.route(
                language=language,
                operation=operation,
                request=request,
                **kwargs,
            )

        cleaned_request = str(request).strip()

        if language is not None:
            resolved_language = normalize_language_name(language)
        else:
            detected = detect_language(cleaned_request)
            raw_lang = detected.get("language") if isinstance(detected, dict) else detected
            resolved_language = normalize_language_name(raw_lang)

        if operation is None:
            detection = self.operation_detector.detect(cleaned_request)
            resolved_operation = detection.get("operation")
        else:
            resolved_operation = normalize_operation(operation)

        return self.route(
            language=resolved_language,
            operation=resolved_operation,
            request=cleaned_request,
            **kwargs,
        )

    # ========================================================
    # INTERNAL RESPONSE HELPERS
    # ========================================================

    def _handler_name(
        self,
        operation: str,
        handler: ProgrammingHandler,
    ) -> str:
        if handler == DEFAULT_HANDLERS.get(operation):
            return HANDLER_NAMES.get(operation, _safe_handler_name(handler))

        return _safe_handler_name(handler)

    def _standardize_response(
        self,
        raw_result: Any,
        language: Optional[str],
        operation: str,
        request: str,
        handler_name: str,
    ) -> Dict[str, Any]:
        formatted_prompt = None
        system_prompt = None
        user_prompt = None
        metadata = {}

        if isinstance(raw_result, dict):
            formatted_prompt = raw_result.get("formatted_prompt") or raw_result.get("prompt")
            system_prompt = raw_result.get("system_prompt")
            user_prompt = raw_result.get("user_prompt")
            metadata = raw_result.get("metadata", {})
        elif isinstance(raw_result, str):
            formatted_prompt = raw_result

        return {
            "status": "success",
            "handled": True,
            "fallback": False,
            "operation": operation,
            "language": language,
            "request": request,
            "handler": handler_name,
            "formatted_prompt": formatted_prompt,
            "system_prompt": system_prompt,
            "user_prompt": user_prompt,
            "metadata": metadata,
            "error": None,
        }

    def _fallback_response(
        self,
        request: str,
        language: Optional[str],
        operation: Optional[str],
        reason: str,
    ) -> Dict[str, Any]:
        return {
            "status": "fallback",
            "handled": False,
            "fallback": True,
            "operation": operation,
            "language": language,
            "request": request,
            "handler": None,
            "formatted_prompt": None,
            "system_prompt": None,
            "user_prompt": None,
            "metadata": {"fallback_reason": reason},
            "error": None,
        }

    def _error_response(
        self,
        message: str,
        language: Optional[str],
        operation: Optional[str],
        request: Optional[str],
    ) -> Dict[str, Any]:
        return {
            "status": "error",
            "handled": False,
            "fallback": False,
            "operation": operation,
            "language": language,
            "request": request,
            "handler": None,
            "formatted_prompt": None,
            "system_prompt": None,
            "user_prompt": None,
            "metadata": {},
            "error": message,
        }


# ============================================================
# CONVENIENCE WRAPPER FOR ORCHESTRATOR
# ============================================================

_router_instance = None

def process_programming_query(
    request: str,
    language: Optional[str] = None,
    operation: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Convenience functional entrypoint for Orchestrator integration.
    """
    global _router_instance
    if _router_instance is None:
        _router_instance = ProgrammingRouter()
    return _router_instance.process(
        request=request,
        language=language,
        operation=operation,
        **kwargs,
    )