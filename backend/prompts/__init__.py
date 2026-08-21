"""
========================================================
LOCAL LLM STUDIO - Prompts Registry Package
========================================================
"""

from .math_prompt import get_math_prompt


def get_domain_prompt(domain: str = "programming", language: str = "English", mode: str = "general") -> str:
    """
    Main entry point for retrieving dynamic, localized system prompts.
    Used directly by ChatService.
    """
    domain_clean = domain.lower().strip() if domain else ""
    mode_clean = mode.lower().strip() if mode else ""

    # Route to Math Engine prompt if mode or domain requests math/calculations
    if mode_clean in ["math", "symbolic_math"] or domain_clean in ["math", "mathematics", "calculations"]:
        return get_math_prompt(language=language, mode=mode)

    # Fallback default prompt
    return (
        f"You are Local LLM Studio, an offline AI assistant engineered for high-performance offline learning. "
        f"Answer clearly in {language}. Provide step-by-step reasoning for technical questions."
    )