from pathlib import Path
from extractors.pdf_extractor import extract_text

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "sample-documents" / "invoice.pdf"

text = extract_text(file_path)

print(text)