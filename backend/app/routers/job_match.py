from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Form
import os

from app.schemas.job_match import JobMatchResponse
from app.services.pdf_parser import extract_text_from_pdf
from app.services.llm_services import match_resume_to_job

router = APIRouter()

@router.post(
    "/match-job",
    response_model=JobMatchResponse
)
async def match_job(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    path = f"temp_{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    resume_text = extract_text_from_pdf(path)

    result = match_resume_to_job(
        resume_text,
        job_description
    )

    os.remove(path)

    return result
