import os
import fitz

def draw_rectangles(pdf_path, matches):
    doc = fitz.open(pdf_path)

    for match in matches:
        # Prevent crashing if a page number is out of bounds (0-indexed adjustment)
        if match["page"] - 1 >= len(doc) or match["page"] - 1 < 0:
            continue
            
        page = doc[match["page"] - 1]

        # REBALANCED BOUNDS: Tightened padding to keep the boundary box perfectly inside the column lane
        rect = fitz.Rect(
            match["x0"] - 5,         # Left margin buffer
            match["top_min"] - 5,    # Top boundary of column values
            match["x1"] - 25,         # Right margin adjusted to avoid lane bleeding
            match["top_max"] + 20     # Bottom baseline boundary underneath the total
        )

        # Assign conditional visualization overlays: Green for MATCH, Red for MISMATCH
        if match["status"] == "MATCH":
            rect_color = (0, 0.8, 0)  # Slightly deeper green for better visibility on white backgrounds
        else:
            rect_color = (1, 0, 0)    # Crimson red alert color

        print(f"DRAWING RECTANGLE ON PAGE {match['page']}: {rect}")

        # Draw the rectangle borders onto the PDF layer canvas
        page.draw_rect(
            rect,
            color=rect_color,
            width=1.5  # Boosted slightly to 1.5 for sharper visual validation
        )

    # Establish dynamic local file system paths securely
    output_dir = "app/storage/reports"
    os.makedirs(output_dir, exist_ok=True) 
    
    output_path = os.path.join(output_dir, "reviewed.pdf")

    # Save and compress the modified artifact layer
    doc.save(output_path, garbage=3, deflate=True)
    doc.close()

    return output_path