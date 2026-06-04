from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Form

from pydantic import BaseModel
import os

from app.schemas.interview import (
    InterviewQuestions,
    AnswerEvaluation
)

from app.services.pdf_parser import extract_text_from_pdf

from app.services.llm_services import (
    generate_interview_questions,
    evaluate_answer
)

router = APIRouter()

@router.post(
    "/generate-interview",
    response_model=InterviewQuestions
)
async def generate_interview(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    path = f"temp_{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    resume_text = extract_text_from_pdf(path)

    result = generate_interview_questions(
        resume_text,
        job_description
    )

    os.remove(path)

    return result

class AnswerRequest(BaseModel):
    question: str
    answer: str

@router.post(
    "/evaluate-answer",
    response_model=AnswerEvaluation
)
async def evaluate_interview_answer(
    request: AnswerRequest
):

    result = evaluate_answer(
        request.question,
        request.answer
    )

    return result