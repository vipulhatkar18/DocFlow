import pymupdf

def extract_text(file_path):
    extracted_text = []

    with pymupdf.open(file_path) as document:
        for page in document:
            text = page.get_text()
            extracted_text.append(text)

    return "\n".join(extracted_text)