from pdf2image import convert_from_path
import pytesseract
from pathlib import Path

POPPLER_PATH = r"C:\Users\mukes\Downloads\ai-hybrid-rag\Release-25.12.0-0\poppler-25.12.0\Library\bin"

PDF_PATH = Path(r"ADEO-AI-Assessment\pdf_a.pdf")

images = convert_from_path(
    PDF_PATH,
    dpi=300,
    poppler_path=POPPLER_PATH
)

print(f"Converted {len(images)} pages")

for i, img in enumerate(images, start=1):
    text = pytesseract.image_to_string(img, lang="eng+ara")
    print(f"\n--- PAGE {i} ---\n")
    print(text[:2000])
