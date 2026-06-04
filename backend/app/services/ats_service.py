from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re


def calculate_match_score(
    resume_text: str,
    job_description: str
):

    # ---------- TF-IDF Score ----------

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    vectors = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    tfidf_score = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0] * 100

    # ---------- Skill Match Score ----------

    resume_words = set(
        re.findall(
            r"\b[a-zA-Z0-9\+\#\.]+\b",
            resume_text.lower()
        )
    )

    jd_words = set(
        re.findall(
            r"\b[a-zA-Z0-9\+\#\.]+\b",
            job_description.lower()
        )
    )

    common_skills = resume_words.intersection(
        jd_words
    )

    if len(jd_words) == 0:
        skill_score = 0
    else:
        skill_score = (
            len(common_skills)
            /
            len(jd_words)
        ) * 100

    # ---------- Final Score ----------

    final_score = (
        0.7 * skill_score
        +
        0.3 * tfidf_score
    )

    return round(final_score)