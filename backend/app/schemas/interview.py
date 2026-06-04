from pydantic import BaseModel
from typing import List


class InterviewQuestions(BaseModel):
    hr_questions: List[str]
    technical_questions: List[str]
    project_questions: List[str]
    behavioral_questions: List[str]


class AnswerEvaluation(BaseModel):
    score: int
    strengths: List[str]
    weaknesses: List[str]
    improved_answer: str