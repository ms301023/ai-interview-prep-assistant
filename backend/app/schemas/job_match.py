from pydantic import BaseModel
from typing import List


class JobMatchResponse(BaseModel):
    match_score: int
    matched_skills: List[str]
    missing_skills: List[str]
    resume_gaps: List[str]
    improvement_suggestions: List[str]