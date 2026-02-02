from qdrant_client import QdrantClient

client = QdrantClient(path="qdrant_data")

res = client.scroll(
    collection_name="documents",
    limit=50,
    with_payload=True,
)

ids = set()

for p in res[0]:
    ids.add(p.payload.get("doc_id"))

print("\nDOC IDS FOUND IN QDRANT:\n")

for i in sorted(ids):
    print(" -", i)
