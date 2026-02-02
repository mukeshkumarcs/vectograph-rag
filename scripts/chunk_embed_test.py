from pathlib import Path
from app.ingestion.pdf_loader import load_pdf
from app.ingestion.chunker import chunk_text
from app.retrieval.vector_store import VectorStore

PDF = Path("ADEO-AI-Assessment/pdf_a.pdf")

doc = load_pdf(PDF)

chunks = []

for page in doc["pages"]:
    page_chunks = chunk_text(
        page["text"],
        doc_id=doc["doc_id"],
        page=page["page"]
    )
    chunks.extend(page_chunks)

print("Total chunks:", len(chunks))

store = VectorStore()
store.add_chunks(chunks)

results = store.search("muscle spindle receptors")

for r in results:
    print("\nScore:", r.score)
    print(r.payload["doc_id"], r.payload["page"], r.payload["chunk_id"])
