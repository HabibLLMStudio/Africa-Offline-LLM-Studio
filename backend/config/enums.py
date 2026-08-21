"""
=========================================================
Africa Offline AI Studio

System Enumerations (Domain Types)

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026
=========================================================
"""

from enum import Enum


class Language(str, Enum):
    """Supported international and regional African languages."""

    ENGLISH = "english"
    HAUSA = "hausa"
    YORUBA = "yoruba"
    IGBO = "igbo"
    SWAHILI = "swahili"
    FRENCH = "french"
    ARABIC = "arabic"
    PIDGIN = "pidgin"


class Subject(str, Enum):
    """Supported academic domains across curricula."""

    MATHEMATICS = "mathematics"
    PHYSICS = "physics"
    CHEMISTRY = "chemistry"
    BIOLOGY = "biology"
    ENGLISH_LANGUAGE = "english"
    COMPUTER_SCIENCE = "computer"
    SOCIAL_STUDIES = "social_studies"
    CIVIC_EDUCATION = "civic_education"
    ECONOMICS = "economics"
    AGRICULTURAL_SCIENCE = "agricultural_science"
    GENERAL = "general"


class Level(str, Enum):
    """Supported educational target tiers."""

    PRIMARY = "primary"
    JSS = "jss"          # Junior Secondary School
    SSS = "sss"          # Senior Secondary School
    TERTIARY = "tertiary"
    UNIVERSITY = "university"
    GENERAL = "general"


class ExamBody(str, Enum):
    """Regional examination bodies for targeted question generation."""

    WAEC = "waec"
    JAMB = "jamb"
    NECO = "neco"
    BECE = "bece"
    NABTEB = "nabteb"