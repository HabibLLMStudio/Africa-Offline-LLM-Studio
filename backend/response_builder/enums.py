"""
Africa Offline AI Studio - Response Builder Enums

Strict enum definitions for statuses, types, subjects, education levels,
languages, and engine types across all offline AI engines.
"""

from enum import Enum


class ResponseStatus(str, Enum):
    SUCCESS = "success"
    ERROR = "error"
    STREAM = "stream"


class ResponseType(str, Enum):
    """Categorical response types to keep architecture scalable."""
    CHAT = "chat"
    ACADEMIC = "academic"
    PROGRAMMING = "programming"
    VISION = "vision"
    VOICE = "voice"
    RAG = "rag"
    TRANSLATION = "translation"
    SYSTEM = "system"
    STREAM = "stream"


class EngineType(str, Enum):
    CHAT = "chat_engine"
    ACADEMIC = "academic_engine"
    PROGRAMMING = "programming_engine"
    RAG = "rag_engine"
    MATH = "math_engine"
    PHYSICS = "physics_engine"
    CHEMISTRY = "chemistry_engine"
    BIOLOGY = "biology_engine"
    TRANSLATION = "translation_engine"
    VOICE = "voice_engine"
    OCR = "ocr_engine"
    IMAGE = "image_engine"
    VISION = "vision_engine"
    CURRICULUM = "curriculum_engine"
    EXAM = "exam_engine"
    ASSESSMENT = "assessment_engine"
    ANIMATION = "animation_engine"
    REASONING = "reasoning_engine"
    LOCAL_LLM = "local_llm_engine"
    SYSTEM = "system_engine"


class Subject(str, Enum):
    GENERAL = "General"
    
    # Mathematics & Computing
    MATHEMATICS = "Mathematics"
    FURTHER_MATHEMATICS = "Further Mathematics"
    COMPUTER_STUDIES = "Computer Studies"
    ICT = "ICT"
    PROGRAMMING = "Programming"
    AI = "Artificial Intelligence"
    DATA_SCIENCE = "Data Science"
    CYBER_SECURITY = "Cyber Security"
    
    # Sciences
    PHYSICS = "Physics"
    CHEMISTRY = "Chemistry"
    BIOLOGY = "Biology"
    AGRICULTURAL_SCIENCE = "Agricultural Science"
    BASIC_SCIENCE = "Basic Science"
    BASIC_TECHNOLOGY = "Basic Technology"
    ANIMAL_HUSBANDRY = "Animal Husbandry"
    
    # Humanities & Social Sciences
    ENGLISH = "English"
    LITERATURE = "Literature in English"
    SOCIAL_STUDIES = "Social Studies"
    CIVIC_EDUCATION = "Civic Education"
    GOVERNMENT = "Government"
    ECONOMICS = "Economics"
    COMMERCE = "Commerce"
    ACCOUNTING = "Financial Accounting"
    HISTORY = "History"
    GEOGRAPHY = "Geography"
    
    # Religion & Languages
    CRS = "Christian Religious Studies"
    IRS = "Islamic Religious Studies"
    YORUBA = "Yoruba"
    HAUSA = "Hausa"
    IGBO = "Igbo"
    FRENCH = "French"
    ARABIC = "Arabic"
    
    # Vocations & Arts
    MUSIC = "Music"
    FINE_ART = "Fine Art"
    HOME_ECONOMICS = "Home Economics"
    TECHNICAL_DRAWING = "Technical Drawing"


class EducationLevel(str, Enum):
    NURSERY = "Nursery"
    PRIMARY = "Primary"
    JSS = "Junior Secondary (JSS)"
    SSS = "Senior Secondary (SSS)"
    POLYTECHNIC = "Polytechnic"
    COLLEGE_OF_EDUCATION = "College of Education"
    UNIVERSITY = "University"
    POSTGRADUATE = "Postgraduate"
    GENERAL = "General"


class Language(str, Enum):
    ENGLISH = "English"
    HAUSA = "Hausa"
    YORUBA = "Yoruba"
    IGBO = "Igbo"
    PIDGIN = "Nigerian Pidgin"
    SWAHILI = "Swahili"
    FRENCH = "French"
    ARABIC = "Arabic"