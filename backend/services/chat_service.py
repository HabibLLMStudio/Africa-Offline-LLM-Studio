"""
Local LLM Studio
Chat Service
Author: Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026
===========================================================
"""

from database import database
from llm import answer_chat_question
from services.response_builder import build_chat_response

class ChatService:
    def __init__(self):
        pass

    def process_chat_message(self, question: str, user_id: str = None):
        """
        Orchestrates responses for standard user interactions inside the workspace.
        """
        # Call the updated offline workspace assistant function
        return answer_chat_question(question=question)

# CRITICAL FIX: Create the lowercase instance that main.py is trying to import!
chat_service = ChatService()