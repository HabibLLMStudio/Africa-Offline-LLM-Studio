"""
Africa Offline AI Studio - Validators

Validation utilities for payload parameters, confidence scores, and metadata.
"""

from typing import Any, Dict
from .enums import EducationLevel, Language, Subject


def validate_confidence(confidence: float) -> float:
    """Clamps confidence score strictly between 0.0 and 1.0."""
    return max(0.0, min(1.0, float(confidence)))


def validate_metadata(metadata: Any) -> Dict[str, Any]:
    """Ensures metadata is always a valid dictionary."""
    if isinstance(metadata, dict):
        return metadata
    return {}