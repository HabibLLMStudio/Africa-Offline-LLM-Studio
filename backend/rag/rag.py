# ----------------------------------------------------------
# Local RAG Import
# ----------------------------------------------------------

vector_store = None

try:
    from backend.rag.vector_store import vector_store
except ImportError:
    try:
        from ..rag.vector_store import vector_store
    except Exception:
        try:
            from .rag_service import vector_store
        except Exception:
            logger.info(
                "📚 Vector store unavailable. RAG disabled."
            )