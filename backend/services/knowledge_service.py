# FILE NAME: backend/services/knowledge_service.py
import re

# Your structured raw educational data
KNOWLEDGE_DATA = [
  {
    "subject": "STATISTICS",
    "topic": "Introduction to Statistics",
    "keywords": ["statistics", "definition of statistics", "what is statistics"],
    "content": "Statistics is the branch of mathematics concerned with the collection, organization, presentation, analysis, and interpretation of numerical data for decision-making and forecasting."
  },
  {
    "subject": "STATISTICS",
    "topic": "Population and Sample",
    "keywords": ["population", "sample", "what is population", "definition of population", "population in statistics", "population versus sample"],
    "content": "In statistics, a 'population' represents the entire, complete group of individuals, objects, or measurements under investigation. A 'sample' is a smaller, representative subset selected from that population used to make inferences about the whole."
  },
  {
    "subject": "MATHEMATICS",
    "topic": "Quadratic Equations",
    "keywords": ["quadratic", "quadratic equation", "quadratic formula", "solving quadratic equations"],
    "content": "A quadratic equation is a second-degree polynomial equation of the form ax² + bx + c = 0, where a ≠ 0. It can be solved using the quadratic formula: x = [-b ± √(b² - 4ac)] / 2a."
  },
  {
    "subject": "MATHEMATICS",
    "topic": "Laws of Indices",
    "keywords": ["indices", "laws of indices", "exponent rules", "powers"],
    "content": "The laws of indices define the rules for simplifying expressions with powers. Key rules include: (1) Multiplication: a^m * a^n = a^(m+n), (2) Division: a^m / a^n = a^(m-n), and (3) Power of a power: (a^m)^n = a^(m*n)."
  },
  {
    "subject": "PHYSICS",
    "topic": "Newton's Laws of Motion",
    "keywords": ["newton", "laws of motion", "inertia", "action and reaction", "force"],
    "content": "Sir Isaac Newton's three laws of motion describe the relationship between a body and the forces acting upon it. First Law: Objects resist changes in their state of motion (Inertia). Second Law: Force equals mass times acceleration (F=ma). Third Law: For every action, there is an equal and opposite reaction."
  },
  {
    "subject": "PHYSICS",
    "topic": "Ohm's Law",
    "keywords": ["ohms law", "resistance", "voltage", "current", "electricity"],
    "content": "Ohm's Law states that the current (I) flowing through a conductor between two points is directly proportional to the voltage (V) across the two points, and inversely proportional to the resistance (R). Formula: V = I * R."
  },
  {
    "subject": "CHEMISTRY",
    "topic": "Acids, Bases, and pH",
    "keywords": ["acid", "base", "acids and bases", "ph scale", "litmus"],
    "content": "An acid is a substance that donates hydrogen ions (H+) in aqueous solutions and has a pH less than 7. A base (alkali) is a substance that accepts hydrogen ions (or releases OH- ions) and has a pH greater than 7. Neutral substances have a pH of exactly 7."
  },
  {
    "subject": "BIOLOGY",
    "topic": "Photosynthesis",
    "keywords": ["photosynthesis", "how plants make food", "chloroplast", "chlorophyll"],
    "content": "Photosynthesis is the biochemical process by which green plants, algae, and some bacteria convert light energy (usually from the Sun) into chemical energy (glucose), using carbon dioxide and water while releasing oxygen as a byproduct. Equation: 6CO₂ + 6H₂O + Light -> C₆H₁₂O₆ + 6O₂."
  },
  {
    "subject": "BIOLOGY",
    "topic": "DNA Structure",
    "keywords": ["dna", "deoxyribonucleic acid", "double helix", "genetics"],
    "content": "DNA (Deoxyribonucleic Acid) is the molecule that carries the genetic instructions for the development, functioning, growth, and reproduction of all known living organisms. It consists of two strands coiled around each other in a double helix, held together by nitrogenous base pairs: Adenine-Thymine (A-T) and Cytosine-Guanine (C-G)."
  },
  {
    "subject": "ENGLISH",
    "topic": "Parts of Speech - Nouns and Verbs",
    "keywords": ["noun", "verb", "parts of speech", "grammar"],
    "content": "In English grammar, a Noun is a word that names a person, place, thing, or idea (e.g., 'teacher', 'city', 'gravity'). A Verb is a word that describes an action, state, or occurrence (e.g., 'run', 'exist', 'happen')."
  },
  {
    "subject": "COMPUTER SCIENCE",
    "topic": "CPU and Von Neumann Architecture",
    "keywords": ["cpu", "central processing unit", "von neumann", "hardware", "how computer works"],
    "content": "The Central Processing Unit (CPU) is the primary component of a computer that acts as its 'brain.' In the Von Neumann architecture, the CPU contains an Arithmetic Logic Unit (ALU) for calculations, a Control Unit (CU) to direct operations, and internal Registers to store temporary instructions and data."
  },
  {
    "subject": "PROGRAMMING",
    "topic": "Object-Oriented Programming (OOP)",
    "keywords": ["oop", "object oriented programming", "class", "object", "inheritance", "polymorphism", "encapsulation"],
    "content": "Object-Oriented Programming (OOP) is a programming paradigm based on the concept of 'objects', which can contain data (attributes) and code (methods). The four fundamental principles of OOP are Encapsulation, Inheritance, Polymorphism, and Abstraction."
  }
]

class KnowledgeService:
    """Provides professional, rapid lookups against local subject facts."""
    
    def __init__(self, data):
        self.data = data

    def search(self, question: str, detected_subject: str = None) -> dict:
        normalized_q = question.lower().strip()
        best_match = None
        highest_score = 0

        for entry in self.data:
            score = 0
            
            # Boost score if the subject detector accurately maps it
            if detected_subject and str(detected_subject).upper() == entry["subject"]:
                score += 2

            # Match keywords
            for keyword in entry["keywords"]:
                # Check for exact keyword word matching
                if re.search(r'\b' + re.escape(keyword.lower()) + r'\b', normalized_q):
                    score += 5

            if score > highest_score and score >= 5: # Requires at least one keyword match
                highest_score = score
                best_match = entry

        if best_match:
            return {
                "found": True,
                "subject": best_match["subject"],
                "topic": best_match["topic"],
                "answer": best_match["content"]
            }

        return {"found": False, "subject": None, "topic": None, "answer": None}

# Instantiate the instance that llm.py expects to import
knowledge = KnowledgeService(KNOWLEDGE_DATA)