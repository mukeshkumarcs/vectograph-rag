import uuid
import re


def chunk_text(text, doc_id, page, size=500, overlap=80):

    words = re.split(r"\s+", text)

    chunks = []

    start = 0
    while start < len(words):

        end = start + size
        chunk_words = words[start:end]

        chunk_text = " ".join(chunk_words)

        chunks.append({
            "chunk_id": str(uuid.uuid4()),
            "doc_id": doc_id,
            "page": page,
            "text": chunk_text
        })

        start += size - overlap

    return chunks
