from pathlib import Path

from app.ingestion.ocr import ocr_pdf
from app.ingestion.chunker import chunk_text
from app.ingestion.entities import extract_entities

from app.retrieval.vector_store import VectorStore
from app.retrieval.graph_store import GraphStore

PDF_DIR = Path("ADEO-AI-Assessment")


def main():

    vector = VectorStore()
    graph = GraphStore()

    for pdf_path in PDF_DIR.glob("*.pdf"):

        doc_id = pdf_path.stem

        print(f"\n📄 Ingesting: {pdf_path.name}")

        pages = ocr_pdf(pdf_path)

        all_chunks = []

        for p in pages:

            chunks = chunk_text(
                text=p["text"],
                doc_id=doc_id,
                page=p["page"],
            )

            all_chunks.extend(chunks)

        print(f" → {len(all_chunks)} chunks")

        # -------------------------
        # VECTOR INGEST
        # -------------------------
        vector.add_chunks(all_chunks)

        # -------------------------
        # GRAPH INGEST
        # -------------------------
        with graph.driver.session() as session:

            for c in all_chunks:

                entities = extract_entities(c["text"])

                session.run(
                    """
                    MERGE (ch:Chunk {id:$id})
                    SET ch.page=$page,
                        ch.text=$text,
                        ch.doc_id=$doc

                    WITH ch
                    UNWIND $entities AS e
                        MERGE (ent:Entity {name:e})
                        MERGE (ch)-[:MENTIONS]->(ent)
                    """,
                    id=c["chunk_id"],
                    page=c["page"],
                    text=c["text"],
                    doc=c["doc_id"],
                    entities=[e["text"] for e in entities],
                )

    vector.close()
    graph.close()

    print("\n✅ INGESTION COMPLETE")


if __name__ == "__main__":
    main()
