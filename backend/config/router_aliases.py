"""
=========================================================
Africa Offline AI Studio

Router Mappings and Domain Aliases Configuration

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Holds canonical domain aliases, intent route mappings, and engine priority
configurations used by EngineRouter to resolve target execution engines.
=========================================================
"""

from typing import Dict

# Normalizes variations or specialized topics to canonical engine keys
DOMAIN_ALIASES: Dict[str, str] = {
    # Mathematics
    "math": "mathematics",
    "algebra": "mathematics",
    "calculus": "mathematics",
    "geometry": "mathematics",
    "statistics": "mathematics",
    "arithmetic": "mathematics",
    
    # Physics
    "phys": "physics",
    "mechanics": "physics",
    "thermodynamics": "physics",
    
    # Chemistry
    "chem": "chemistry",
    "organic_chemistry": "chemistry",
    "inorganic_chemistry": "chemistry",
    
    # Social Studies
    "social_studies": "social_studies",
    "social_study": "social_studies",
    "civics": "social_studies",
    "government": "social_studies",
    
    # Programming & Computer Science
    "code": "programming",
    "python": "programming",
    "coding": "programming",
    "computer_science": "programming",
    "software_engineering": "programming",
    
    # System / RAG
    "general_ai": "general",
    "rag": "rag",
    "search": "rag",
}

# Advanced composite routes combining subject and intent for specialized sub-engines
# Format: "{subject}_{intent}": "target_engine_key"
INTENT_ROUTE_MAP: Dict[str, str] = {
    # Math specialized engines
    "mathematics_graph": "graph_engine",
    "mathematics_plot": "graph_engine",
    "mathematics_teach": "math_tutor_engine",
    "mathematics_solve": "mathematics",
    
    # Programming specialized engines
    "programming_debug": "code_debugger_engine",
    "programming_refactor": "code_refactor_engine",
    
    # General / RAG specialized engines
    "general_search": "rag",
    "general_document": "rag",
}