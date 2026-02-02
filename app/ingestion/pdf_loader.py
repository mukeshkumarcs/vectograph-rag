from pathlib import Path
from .ocr import ocr_pdf


def load_pdf(pdf_path: Path):
    pages = ocr_pdf(pdf_path)

    return {
        "doc_id": pdf_path.stem,
        "pages": pages
    }
