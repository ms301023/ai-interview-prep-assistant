# AI Interview Preparation Assistant

AI-powered interview preparation platform built using FastAPI, OpenRouter LLMs, TF-IDF, and Cosine Similarity.

## Features

### Resume Analyzer

- ATS Score
- Skills Extraction
- Strengths & Weaknesses
- Resume Improvement Suggestions
- Interview Questions

### Job Match Analyzer

- Resume vs Job Description Matching
- Skill Gap Detection
- Match Score
- Improvement Suggestions

### Mock Interview Engine

- HR Questions
- Technical Questions
- Project Questions
- Behavioral Questions

### Answer Evaluation

- Score Answers
- Strengths & Weaknesses
- Improved Responses

## Tech Stack

Backend:

- FastAPI
- Python
- OpenRouter
- PyPDF
- Scikit-learn

AI:

- NVIDIA Nemotron 3 Ultra

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
