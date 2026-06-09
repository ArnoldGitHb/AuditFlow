def reconcile_totals(extracted_data, bold_totals):
    results = []

    # Sort all extracted elements top-to-bottom natively
    sorted_items = sorted(extracted_data, key=lambda x: x["top"])

    for total in bold_totals:
        values_above = []
        matched_items = []

        total_top = total["top"]
        total_x = total["x0"]

        # 1. Isolate text blocks within the same vertical column lane
        column_items = []
        for item in sorted_items:
            try:
                text = item["text"].strip()
                
                # Skip header labels
                if "FY" in text.upper() or "YEAR" in text.upper():
                    continue

                cleaned = text.replace("$", "").replace(",", "").strip()
                if cleaned == "":
                    continue
                # Reject mixed text values like FY 2024
                if not cleaned.replace(".", "").isdigit():
                    continue

                # Pre-verify that the text content is a valid numeric value
                _ = float(cleaned)

                # Match columns operating within a 60pt horizontal variance
                if abs(item["x0"] - total_x) < 35:
                    column_items.append(item)
            except ValueError:
                continue

        # 2. Sort column elements from bottom-to-top (closest to the total first)
        column_items = sorted(column_items, key=lambda x: x["top"], reverse=True)

        collecting = False

        for item in column_items:
            try:
                text = item["text"].strip()
                cleaned = text.replace("$", "").replace(",", "").strip()
                value = float(cleaned)

                # Anchor point: Locate the total row item to begin calculation
                if not collecting:
                    if abs(value - total["value"]) < 1 and abs(item["top"] - total_top) < 20:
                        collecting = True
                        continue  # Skip adding the total itself into the calculation array
                
                if collecting:
                    # Guard rail: If we encounter an identical total flag value, bypass it
                    if abs(value - total["value"]) < 1:
                        continue

                    # BOUNDARY STOP: Stop ascending if we encounter a bold element (e.g. preceding headers)
                    if "bold" in item.get("font", "").lower():
                        break

                    values_above.append(value)
                    matched_items.append(item)

            except ValueError:
                continue
        
        # 3. Structural Validation Filters
        if len(values_above) < 2 or not matched_items:
            continue

        calculated_sum = sum(values_above)
        difference = round(calculated_sum - total["value"], 2)
     
        # 4. Safely construct and append results dictionary
        results.append({
            "expected_total": total["value"],
            "calculated_total": calculated_sum,
            "difference": difference,
            "values_used": values_above[::-1],  # Reverse to restore top-to-bottom reading sequence
            "status": "MATCH" if abs(difference) < 1 else "MISMATCH",
            "x0": total["x0"],
            "x1": total["x0"] + 80,
            "top_min": min([item["top"] for item in matched_items]),
            "top_max": total["top"],
            "page": total["page"]
        })

    return results



