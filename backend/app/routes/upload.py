from fastapi import APIRouter, UploadFile, File
import os

from app.services.pdf_reader import extract_pdf_data
from app.services.column_detector import detect_columns
from app.services.bold_detector import detect_bold_values
from app.services.reconciliation import reconcile_totals
from app.services.pdf_marker import draw_rectangles

router = APIRouter(prefix="/upload", tags=["Upload"])

TEMP_UPLOAD_FOLDER = "app/storage/uploads"

@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):

    os.makedirs(TEMP_UPLOAD_FOLDER, exist_ok=True)

    temp_file_path = os.path.join(
        TEMP_UPLOAD_FOLDER,
        file.filename
    )

    with open(temp_file_path, "wb") as buffer:
        buffer.write(await file.read())

    extracted_data = extract_pdf_data(temp_file_path)

    columns = detect_columns(extracted_data)

    bold_totals = detect_bold_values(extracted_data)

    reconciliation_results = reconcile_totals(
        extracted_data,
        bold_totals
    )

    # DRAW RECTANGLES
    draw_rectangles(
        temp_file_path,
        reconciliation_results
    )

    return {
        "filename": file.filename,
        "pdf_url": "/reports/reviewed.pdf",
        "columns": columns,
        "bold_totals": bold_totals,
        "results": reconciliation_results
    }
