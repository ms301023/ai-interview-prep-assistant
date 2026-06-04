from fastapi import APIRouter, UploadFile
from app.schemas.resume import ResumeAnalysis
import os

from app.services.pdf_parser import extract_text_from_pdf
from app.services.llm_services import analyze_resume

router = APIRouter()

@router.post(
    "/upload-resume",
    response_model=ResumeAnalysis
)
async def upload_resume(file: UploadFile):

    path = f"temp_{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    resume_text = extract_text_from_pdf(path)

    result = analyze_resume(resume_text)

    os.remove(path)

    return result