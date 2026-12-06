import pdfplumber
import camelot


def extract_tables(file_path):
    extracted_tables = []

    with pdfplumber.open(file_path) as document:
        for page in document.pages:
            for table_number, table in enumerate(page.find_tables(), start=1):

                data = table.extract()
                method = "pdfplumber"

                if len(data[0]) < 2:
                    x0, top, x1, bottom = table.bbox

                    region = (
                        f"{x0},{page.height - top},"
                        f"{x1},{page.height - bottom}"
                    )

                    candidates = camelot.read_pdf(
                        str(file_path),
                        pages=str(page.page_number),
                        flavor="network",
                        table_regions=[region]
                    )

                    if (
                        len(candidates) == 1
                        and candidates[0].shape[1] > 1
                        and candidates[0].shape[0] == len(data)
                    ):
                        data = candidates[0].df.values.tolist()
                        method = "camelot_network"

                extracted_tables.append({
                    "page": page.page_number,
                    "table_number": table_number,
                    "rows": len(data),
                    "columns": len(data[0]),
                    "method": method,
                    "data": data
                })

    return extracted_tables