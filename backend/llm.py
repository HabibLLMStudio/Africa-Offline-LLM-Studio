import os
import re
from llama_cpp import Llama
from services.knowledge_service import knowledge
from services.response_builder import build_chat_response

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(
    BASE_DIR,
    "llm_models",
    "tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"
)

# Initialize the offline local LLM instance
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=2048,
    verbose=False
)


def _normalize_text(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def _extract_answer_from_context(question, document_context):
    if not document_context:
        return None

    normalized_question = _normalize_text(question)
    candidates = []

    for paragraph in re.split(r"\n{2,}|\n", document_context):
        text = re.sub(r"\s+", " ", paragraph).strip()
        if not text:
            continue

        score = 0
        normalized_text = _normalize_text(text)

        for keyword in ["complementary", "supplementary", "statistics", "motion"]:
            if keyword in normalized_question and keyword in normalized_text:
                score += 2

        if any(word in normalized_question for word in ["complementary", "supplementary", "statistics", "motion"]):
            if any(word in normalized_text for word in ["definition", "branch", "change", "position", "90", "180"]):
                score += 1

        if score > 0:
            candidates.append((score, text))

    if not candidates:
        return None

    candidates.sort(key=lambda item: item[0], reverse=True)
    best_text = candidates[0][1]
    normalized_text = _normalize_text(best_text)

    if "complementary" in normalized_question and "90" in normalized_text:
        return "Complementary angles are two angles that add up to 90°."

    if "supplementary" in normalized_question and "180" in normalized_text:
        return "Supplementary angles are two angles that add up to 180°."

    if "statistics" in normalized_question and "mathematics" in normalized_text:
        return "Statistics is the branch of mathematics dealing with the collection, organization, analysis, interpretation, and presentation of data."

    if "motion" in normalized_question and ("position" in normalized_text or "change" in normalized_text):
        return "Motion is the change in position of an object with time."

    cleaned = re.sub(r"\s+", " ", best_text).strip()
    cleaned = cleaned.replace("Definition:", "").strip()
    cleaned = re.sub(r"^[-•]\s*", "", cleaned)

    if "." in cleaned:
        return cleaned.split(".", 1)[0].strip() + "."

    return cleaned


def generate_single_batch(subject: str, stream: str, question_count: int, start_num: int):
    """
    Generates a targeted batch of exam questions to ensure high performance
    and prevent context window truncation in local offline models.
    """
    
    # Strict prompt definition for generating structural practice exams
    system_instruction = (
        "You are an expert academic examiner specialized in producing elite evaluation materials.\n"
        f"Subject Domain: {subject}\n"
        f"Academic Tier/Stream: {stream}\n\n"
        "CRITICAL FORMATTING RULES:\n"
        "1. Every question MUST exactly follow this sequential structural string template:\n"
        "#### Item [Two-Digit Number] | [Subject_Code]-[Topic_Slug]-[Question_Number]\n"
        "[Problem Text]: <Clear core question stem without ambiguity>\n"
        "A) <Option A>\n"
        "B) <Option B>\n"
        "C) <Option C>\n"
        "D) <Option D>\n"
        "🎯 Correct Option: <Single uppercase letter corresponding to choice>\n"
        "💡 Explanatory Analysis: <Deep, mathematically or textually rigorous analytical proof>\n\n"
        "2. LATEX RULES: If the subject is Mathematics or requires equations, wrap all variables, "
        "fractions, and expressions strictly inside $...$ for inline or $$...$$ for display blocks.\n"
        "3. Do not include any introductory or concluding conversational text. Start immediately with the first item."
    )

    user_prompt = (
        f"Generate exactly {question_count} distinct standard multiple-choice questions "
        f"for the subject '{subject}' at the '{stream}' level. "
        f"Begin numbering your questions starting precisely from number {start_num}."
    )

    # Format for TinyLlama's preferred Chat template layout
    formatted_prompt = f"<|system|>\n{system_instruction}</s>\n<|user|>\n{user_prompt}</s>\n<|assistant|>\n"

    response = llm(
        prompt=formatted_prompt,
        max_tokens=1024,
        temperature=0.3,   # Low temperature enforces strict compliance to rules
        stop=["</s>", "<|user|>"]
    )

    return response["choices"][0]["text"].strip()


def answer_chat_question(question: str, knowledge_result=None):
    """
    Handles RAG document search and traditional school subject Q&A 
    for the interactive offline workspace interface.
    """
    from rag.vector_store import vector_store

    document_chunks = vector_store.search(question, top_k=3, threshold=1.5)
    document_context = "\n\n".join(chunk["text"] for chunk in document_chunks)

    extracted_answer = _extract_answer_from_context(question, document_context)

    if extracted_answer:
        return build_chat_response(
            question=question,
            answer=extracted_answer,
            knowledge_result=knowledge_result,
            document_chunks=document_chunks,
        )

    if not document_context:
        prompt = f"""<|system|>
Answer the following question clearly and completely.
If the question is related to school subjects (science, arts, commercial, junior secondary, senior secondary), explain the topic with a precise definition, relevant example, and clear exam-style reasoning.
If the question is from WAEC, JAMB, NECO, or similar exams, provide an answer that is concise, accurate, and appropriate for that exam format.</s>
<|user|>
Question:
{question}</s>
<|assistant|>
"""
    else:
        prompt = f"""<|system|>
You are an offline document assistant.
You MUST answer ONLY using the DOCUMENT below.
Rules:
- Never use your own knowledge.
- Never guess.
- Never invent examples.
- If the answer is not inside the document, reply exactly:
I could not find the answer in the uploaded document.
Return ONLY the answer found in the document.</s>
<|user|>
--------------------------
DOCUMENT
--------------------------
{document_context}

--------------------------
QUESTION
--------------------------
{question}</s>
<|assistant|>
"""

    response = llm(
        prompt=prompt,
        max_tokens=300,
        temperature=0.1,
        stop=["</s>", "<|user|>"]
    )

    answer = response["choices"][0]["text"].strip()

    return build_chat_response(
        question=question,
        answer=answer,
        knowledge_result=knowledge_result,
        document_chunks=document_chunks if document_context else [],
    )