def build_chat_response(question, answer, knowledge_result, document_chunks):
    """Build a normalized chat response payload with source usage metadata."""

    if knowledge_result.get("found", False):
        feedback = "knowledge"
    elif document_chunks:
        feedback = "documents"
    else:
        feedback = "none"

    return {
        "question": question,
        "knowledge_used": bool(knowledge_result.get("found", False)),
        "document_used": bool(document_chunks),
        "answer": answer,
        "feedback": feedback,
    }
