def detect_bold_values(extracted_data):

    bold_values = []

    for item in extracted_data:

        font_name = item["font"].lower()

        if "bold" in font_name:

            try:
                value = float(item["text"].replace(",", ""))

                bold_values.append({
                    "value": value,
                    "x0": item["x0"],
                    "top": item["top"],
                    "page": item["page"]
                })

            except:
                continue

    return bold_values