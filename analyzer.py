from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

skills_db = [
    "python",
    "java",
    "c++",
    "sql",
    "html",
    "css",
    "javascript",
    "react",
    "nodejs",
    "flask",
    "django",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "numpy",
    "pandas",
    "scikit-learn",
    "git",
    "github",
    "aws",
    "docker"
]

def extract_text(pdf_path):
    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text.lower()


def analyze_resume(resume_text, job_description):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(
        vectors[0],
        vectors[1]
    )[0][0]

    ats_score = round(similarity * 100, 2)

    resume_skills = []

    for skill in skills_db:
        if skill in resume_text:
            resume_skills.append(skill)

    jd_skills = []

    for skill in skills_db:
        if skill in job_description.lower():
            jd_skills.append(skill)

    missing_skills = list(
        set(jd_skills) - set(resume_skills)
    )

    suggestions = []

    if ats_score < 50:
        suggestions.append(
            "Add more keywords from the job description."
        )

    if len(missing_skills) > 0:
        suggestions.append(
            "Add missing skills if you have experience with them."
        )

    return ats_score, missing_skills, suggestions