import pdfplumber

def extract_pdf_data(pdf_path):

    extracted_items = []

    with pdfplumber.open(pdf_path) as pdf:

        for page_number, page in enumerate(pdf.pages):

            words = page.extract_words(
                extra_attrs=["fontname", "size"]
            )

            for word in words:

                extracted_items.append({
                    "text": word["text"],
                    "x0": word["x0"],
                    "top": word["top"],
                    "font": word.get("fontname", ""),
                    "size": word.get("size", 0),
                    "page": page_number + 1
                })

    return extracted_items