def chunk_text(text, chunk_size=250, overlap=50):
    """
    Split text into overlapping chunks for better retrieval.
    """

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        chunk = words[start:start + chunk_size]

        chunks.append(" ".join(chunk))

        start += (chunk_size - overlap)

    return chunks