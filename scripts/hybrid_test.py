from app.retrieval.hybrid import HybridRetriever

retriever = HybridRetriever()

query = "How do muscle spindles work?"

results = retriever.retrieve(query)

print("\nHYBRID RESULTS\n")

for r in results:
    print("Source:", r["source"])
    print("Page:", r["page"])
    print("Chunk:", r["chunk_id"])
    print(r["text"][:200])
    print("-" * 60)

retriever.close()
