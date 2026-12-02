from fastapi import APIRouter, UploadFile, File
from services.pdf_service import save_uploaded_file

router = APIRouter(
    prefix="/api",
    tags=["Documents"]
)

@router.post("/upload")
async def upload_document(
        file: UploadFile = File(...)
):
    file_path = await save_uploaded_file(file)

    return {
        "message": "Document uploaded successfully",
        "file": file.filename,
        "path": file_path
    }
