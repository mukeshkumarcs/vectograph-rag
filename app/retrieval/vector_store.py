from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance, PointStruct
from sentence_transformers import SentenceTransformer
import uuid

MODEL_NAME = "BAAI/bge-base-en-v1.5"


class VectorStore:

    def __init__(self, path="./qdrant_data"):
        self.client = QdrantClient(path=path)
        self.model = SentenceTransformer(MODEL_NAME)

        self.collection = "documents"

        if not self.client.collection_exists(self.collection):
            self.client.create_collection(
                collection_name=self.collection,
                vectors_config=VectorParams(
                    size=self.model.get_sentence_embedding_dimension(),
                    distance=Distance.COSINE,
                ),
            )

    def add_chunks(self, chunks):

        vectors = self.model.encode(
            [c["text"] for c in chunks],
            normalize_embeddings=True,
        )

        points = []

        for idx, c in enumerate(chunks):

            points.append(
                PointStruct(
                    id=str(uuid.uuid4()),   # 👈 ALWAYS UUID
                    vector=vectors[idx].tolist(),
                    payload=c,
                )
            )

        print(f"📥 Adding {len(points)} chunks for doc_id={chunks[0]['doc_id']}")

        self.client.upsert(
            collection_name=self.collection,
            points=points,
        )

    def search(self, query, limit=5, search_filter=None):

        embedding = self.model.encode(
            query,
            normalize_embeddings=True
        ).tolist()

        hits = self.client.query_points(
            collection_name=self.collection,
            prefetch=[],
            query=embedding,
            limit=limit,
            with_payload=True,
            query_filter=search_filter,
        )

        return hits.points

    def close(self):
        self.client.close()
