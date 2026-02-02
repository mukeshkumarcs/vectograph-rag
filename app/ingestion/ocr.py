from pdf2image import convert_from_path
import pytesseract
from pathlib import Path
from loguru import logger

POPPLER_PATH = r"C:\Users\mukes\Downloads\ai-hybrid-rag\Release-25.12.0-0\poppler-25.12.0\Library\bin"


def ocr_pdf(pdf_path: Path):
    logger.info(f"OCR started for {pdf_path}")

    images = convert_from_path(
        pdf_path,
        dpi=300,
        poppler_path=POPPLER_PATH
    )

    pages = []

    for idx, img in enumerate(images, start=1):
        try:
            text = pytesseract.image_to_string(img, lang="eng+ara")
            pages.append({
                "page": idx,
                "text": text
            })
        except Exception as e:
            logger.error(f"OCR failed on page {idx}: {e}")

    return pages
