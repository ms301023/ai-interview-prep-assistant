from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)



def parse_json_response(content, fallback):

    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    try:
        return json.loads(content)

    except Exception as e:
        print("JSON Parsing Error:", e)
        print(content)

        return fallback




def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume.

    Return ONLY valid JSON.

    Rules:
    1. ATS Score must be between 0 and 100.
    2. Return exactly 10 interview questions.
    3. Every array must contain at least 3 items.
    4. Do not return markdown.

    JSON Format:

    {{
        "ats_score": 0,
        "skills": [],
        "strengths": [],
        "weaknesses": [],
        "resume_improvements": [],
        "questions": []
    }}

    Resume:
    {resume_text}
    """

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    try:
        return json.loads(content)

    except Exception as e:
        print("JSON Parsing Error:", e)
        print(content)

        return {
            "ats_score": 0,
            "skills": [],
            "strengths": [],
            "weaknesses": [],
            "resume_improvements": [],
            "questions": []
        }
    

def match_resume_to_job(
    resume_text,
    job_description
):

    prompt = f"""
    Compare the resume against the job description.

    Return ONLY valid JSON.

    {{
        "matched_skills": [],
        "missing_skills": [],
        "resume_gaps": [],
        "improvement_suggestions": []
    }}

    Resume:
    {resume_text}

    Job Description:
    {job_description}
    """

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    return json.loads(content)


def generate_interview_questions(
    resume_text,
    job_description
):

    prompt = f"""
    Generate interview questions based on:

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Return ONLY JSON.

    return parse_json_response(content, )
    {{
      "hr_questions": [],
      "technical_questions": [],
      "project_questions": [],
      "behavioral_questions": []
    }}

    Rules:
    1. Questions must be personalized to the resume.
    2. Questions must consider the job description.
    3. Technical questions should include core CS concepts, coding problems, and should become progressively harder.
    4. Project questions should reference projects mentioned in the resume.
    5. Return EXACTLY:
       - 3 HR questions
       - 5 Technical questions
       - 5 Project questions
       - 2 Behavioral questions
    """

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    return json.loads(content)


def evaluate_answer(
    question,
    answer
):

    prompt = f"""
    Evaluate this interview answer.

    Question:
    {question}

    Answer:
    {answer}

    Return ONLY JSON.

    {{
      "score": 0,
      "strengths": [],
      "weaknesses": [],
      "improved_answer": ""
    }}

    Score should be between 1 and 10.

    Evaluate:
    1. Technical accuracy
    2. Completeness
    3. Communication clarity
    4. Confidence

    Provide:
    1. 3 strengths
    2. 3 weaknesses
    3. A model answer
    """

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()

    return json.loads(content)