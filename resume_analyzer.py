
import re
import logging

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

SKILLS = [
    "python", "java", "c++", "c", "sql",
    "html", "css", "javascript",
    "machine learning", "deep learning",
    "artificial intelligence", "data science",
    "data analytics", "data analysis",
    "pandas", "numpy", "matplotlib",
    "scikit-learn", "tensorflow", "pytorch",
    "streamlit", "flask", "django",
    "power bi", "tableau", "excel",
    "mysql", "mongodb", "sqlite",
    "git", "github", "android",
    "kotlin", "communication",
    "problem solving", "teamwork"
]


def detect_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def analyze_resume(resume_text, job_description):

    if not resume_text.strip():
        raise ValueError("Resume text is empty")

    if not job_description.strip():
        raise ValueError("Job description is empty")

    resume_skills = detect_skills(resume_text)

    job_skills = detect_skills(job_description)

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    if job_skills:
        skill_score = (
            len(matched_skills) / len(job_skills)
        ) * 100
    else:
        skill_score = 0

    try:

        documents = [resume_text, job_description]

        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        tfidf_matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0] * 100

    except ValueError:

        similarity = 0

    ats_score = round(
        (skill_score * 0.7) + (similarity * 0.3),
        2
    )

    return {
        "ats_score": ats_score,
        "similarity": round(similarity, 2),
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
