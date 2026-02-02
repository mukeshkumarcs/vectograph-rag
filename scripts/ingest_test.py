from pathlib import Path
from app.ingestion.pdf_loader import load_pdf
from app.ingestion.dedupe import page_hash

PDF = Path("ADEO-AI-Assessment/pdf_a.pdf")

doc = load_pdf(PDF)

print(doc["doc_id"])

seen = set()

for page in doc["pages"]:
    h = page_hash(page["text"])
    print("Page", page["page"], "hash", h[:10])
