"""
=========================================================
Africa Offline LLM Studio
Result Schema Specification Standard V1.0
Path: backend/math_engine/result_schema.py

Author: Habib Aliyu Yunus
Description: Enforces strict typing for deterministic 
             SymPy CAS mathematical solutions.
=========================================================
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Step:
    """Represents a single mathematical derivation step."""
    title: str
    explanation: Optional[str] = None
    work: List[str] = field(default_factory=list)


@dataclass
class Verification:
    """Represents symbolic proof verification (LHS = RHS)."""
    verified: bool
    details: Optional[str] = None
    lhs: Optional[str] = None
    rhs: Optional[str] = None


@dataclass
class MathResult:
    """Master Standard V1.0 CAS Payload."""
    status: str  # "success" or "error"
    topic: str
    problem: str
    objective: str
    steps: List[Step]
    answer: str
    given: Optional[List[str]] = field(default_factory=list)
    principle: Optional[str] = None
    verification: Optional[Verification] = None
    concept: Optional[str] = None
    common_mistakes: Optional[List[str]] = field(default_factory=list)
    exam_tip: Optional[str] = None
    difficulty: str = "Junior Secondary"
    curriculum_mapping: List[str] = field(default_factory=lambda: ["WAEC", "NECO", "BECE", "JAMB"])
    estimated_time: str = "2 minutes"
    confidence: str = "100%"
    error_message: Optional[str] = None