from pathlib import Path
from app.ingestion.pdf_loader import load_pdf
from app.ingestion.chunker import chunk_text
from app.ingestion.entities import extract_entities
from app.retrieval.graph_store import GraphStore

PDF = Path("ADEO-AI-Assessment/pdf_a.pdf")

doc = load_pdf(PDF)

graph = GraphStore()

graph.upsert_document(doc["doc_id"])

for page in doc["pages"]:

    chunks = chunk_text(
        page["text"],
        doc_id=doc["doc_id"],
        page=page["page"]
    )

    for chunk in chunks:

        graph.upsert_chunk(chunk)

        ents = extract_entities(chunk["text"])

        for e in ents:
            graph.upsert_entity(e)
            graph.link_chunk_entity(chunk["chunk_id"], e)

graph.close()

print("Graph ingestion complete")
