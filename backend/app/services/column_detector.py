from collections import defaultdict

def detect_columns(extracted_data):

    columns = defaultdict(list)

    for item in extracted_data:

        text = item["text"]

        try:
            value = float(text.replace(",", ""))

            x_position = round(item["x0"] / 10) * 10

            columns[x_position].append(value)

        except:
            continue

    return dict(columns)