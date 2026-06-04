from pydantic import BaseModel
from typing import List



class ResumeAnalysis(BaseModel):
    ats_score: int
    skills: List[str]
    strengths: List[str]
    weaknesses: List[str]
    resume_improvements: List[str]
    questions: List[str]