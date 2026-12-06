from pathlib import Path
from tabulate import tabulate
from extractors.pdf_extractor import extract_text
from extractors.table_extractor import extract_tables
from classifiers.document_classifier import classify_document

BASE_DIR = Path(__file__).resolve().parent.parent

folder = BASE_DIR / "sample-documents"

for file in sorted(folder.glob("*.pdf")):
    print("\n" + "=" * 60)
    print("Document:", file.name)
    print("=" * 60)

    try:
        text = extract_text(file)

        print(text)
        print("Characters extracted:", len(text))

        if not text.strip():
            print("Extraction status: No readable text")
            print("Document type: Not classified")
        else:
            document_type = classify_document(text)
            print("Document type:", document_type)

        tables = extract_tables(file)

        print("Tables detected:", len(tables))

        for table in tables:
            print("\nPage:", table["page"])
            print("Table:", table["table_number"])
            print("Rows:", table["rows"])
            print("Columns:", table["columns"])

            print("Extraction method:", table["method"])

            print(tabulate(
                table["data"][1:],
                headers=table["data"][0],
                tablefmt="grid",
                disable_numparse=True
            ))

    except Exception as e:
        print("Processing failed:", e)