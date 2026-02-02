from app.retrieval.vector_store import VectorStore
from app.retrieval.graph_store import GraphStore
from app.ingestion.entities import extract_entities

from qdrant_client.http.models import (
    Filter,
    FieldCondition,
    MatchValue,
)


class HybridRetriever:
    def __init__(self, top_k: int = 5):
        self.vector = VectorStore()
        self.graph = GraphStore()
        self.top_k = top_k

    def retrieve(self, query, doc_id=None):

        # ----------------------------
        # Vector filter by document
        # ----------------------------

        search_filter = None

        if doc_id:
            search_filter = Filter(
                must=[
                    FieldCondition(
                        key="doc_id",
                        match=MatchValue(value=doc_id),
                    )
                ]
            )

        vector_hits = self.vector.search(
            query,
            limit=self.top_k,
            search_filter=search_filter,
        )

        # --------------------------------------------------
        # 🔥 Normalize ALL Qdrant weird return structures
        # --------------------------------------------------

        # Case 1: ('points', [ScoredPoint...])
        if isinstance(vector_hits, tuple):
            vector_hits = vector_hits[1]

        cleaned_hits = []

        for hit in vector_hits:

            # Sometimes each hit is also wrapped
            if isinstance(hit, tuple):
                for item in hit:
                    cleaned_hits.append(item)
            else:
                cleaned_hits.append(hit)

        vector_chunks = {}

        for hit in cleaned_hits:

            if not hasattr(hit, "payload"):
                continue

            payload = hit.payload
            score = hit.score

            vector_chunks[payload["chunk_id"]] = {
                **payload,
                "score": score,
                "source": "vector",
            }

        # ----------------------------
        # Graph expansion
        # ----------------------------

        entities = extract_entities(query)
        graph_chunks = {}

        with self.graph.driver.session() as session:

            for ent in entities:

                rows = session.run(
                    """
                    MATCH (c:Chunk)-[:MENTIONS]->(e:Entity)
                    WHERE e.name CONTAINS $name
                    RETURN
                        c.id AS chunk_id,
                        c.page AS page,
                        c.text AS text
                    LIMIT 10
                    """,
                    name=ent["text"],
                )

                for r in rows:

                    cid = r["chunk_id"]

                    graph_chunks[cid] = {
                        "chunk_id": cid,
                        "page": r["page"],
                        "text": r["text"],
                        "source": "graph",
                    }

        # ----------------------------
        # Merge vector + graph
        # ----------------------------

        merged = dict(vector_chunks)

        for cid, c in graph_chunks.items():

            if cid in merged:
                merged[cid]["source"] = "vector+graph"
            else:
                merged[cid] = c

        # ----------------------------
        # Sort by score
        # ----------------------------

        results = sorted(
            merged.values(),
            key=lambda x: x.get("score", 0),
            reverse=True,
        )

        return results[:self.top_k]

    def close(self):
        self.graph.close()
