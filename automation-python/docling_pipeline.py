from pathlib import Path
import json

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions,
    TableFormerMode
)
from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption
)

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "sample-documents"
OUTPUT_DIR = Path(__file__).resolve().parent / "docling_outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

options = PdfPipelineOptions()

options.do_ocr = True
options.do_table_structure = True
options.table_structure_options.mode = TableFormerMode.ACCURATE
options.table_structure_options.do_cell_matching = True

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(
            pipeline_options=options
        )
    }
)


def process_document(file):
    result = converter.convert(file, raises_on_error=False)
    status = result.status.value

    print("Conversion status:", status)

    if status not in ("success", "partial_success"):
        print("Conversion failed:", result.errors)
        return

    document = result.document

    markdown = document.export_to_markdown()
    html = document.export_to_html()
    data = document.export_to_dict()

    (OUTPUT_DIR / f"{file.stem}.md").write_text(
        markdown, encoding="utf-8"
    )

    (OUTPUT_DIR / f"{file.stem}.html").write_text(
        html, encoding="utf-8"
    )

    (OUTPUT_DIR / f"{file.stem}.json").write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Pages:", len(document.pages))
    print("Tables detected:", len(document.tables))
    print("Characters extracted:", len(markdown))

    if result.errors:
        print("Warnings:", result.errors)

    if not markdown.strip():
        print("No readable content extracted")

    print("Output files generated")


def main():
    files = sorted(INPUT_DIR.glob("*.pdf"))

    print("Documents found:", len(files))

    for file in files:
        print("\n" + "=" * 60)
        print("Document:", file.name)
        print("=" * 60)

        try:
            process_document(file)
        except Exception as e:
            print("Processing failed:", e)

    print("\nProcessing completed")
    print("Output directory:", OUTPUT_DIR)


if __name__ == "__main__":
    main()