
import re
from io import BytesIO

import pandas as pd
from docx import Document
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILL_GROUPS = {
    "Programming": [
        "python", "java", "c", "c++", "javascript", "sql", "r"
    ],
    "Data Science": [
        "machine learning", "deep learning", "data analysis",
        "pandas", "numpy", "statistics", "data visualization"
    ],
    "Web Development": [
        "html", "css", "react", "node.js", "django",
        "flask", "streamlit", "rest api"
    ],
    "Tools & Platforms": [
        "git", "github", "docker", "aws", "azure",
        "linux", "excel", "power bi"
    ],
    "Core Skills": [
        "communication", "problem solving", "teamwork",
        "leadership", "project management"
    ]
}


def extract_resume_text(uploaded_file):
    """Extract text from an uploaded PDF or DOCX."""

    file_bytes = uploaded_file.getvalue()
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(file_bytes))

        if reader.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")

        pages = [
            page.extract_text() or ""
            for page in reader.pages
        ]

        return "\n".join(pages)

    if filename.endswith(".docx"):
        document = Document(BytesIO(file_bytes))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        table_text = [
            cell.text
            for table in document.tables
            for row in table.rows
            for cell in row.cells
        ]

        return "\n".join(paragraphs + table_text)

    raise ValueError("Please upload a PDF or DOCX file.")


def clean_text(text):
    """Normalize text before analysis."""

    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def find_skills(text):
    """Identify known skills using whole-word matching."""

    cleaned = clean_text(text)
    found = []

    for group, skills in SKILL_GROUPS.items():
        for skill in skills:
            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(skill)
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, cleaned):
                found.append({
                    "category": group,
                    "skill": skill
                })

    return found


def compare_resume(resume_text, job_text):
    """Compare resume and job description."""

    resume_clean = clean_text(resume_text)
    job_clean = clean_text(job_text)

    if not resume_clean or not job_clean:
        raise ValueError("Resume and job description cannot be empty.")

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=5000
    )

    matrix = vectorizer.fit_transform([
        resume_clean,
        job_clean
    ])

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )[0][0] * 100

    resume_skills = find_skills(resume_text)
    job_skills = find_skills(job_text)

    resume_set = {
        item["skill"] for item in resume_skills
    }

    job_set = {
        item["skill"] for item in job_skills
    }

    matched = sorted(resume_set & job_set)
    missing = sorted(job_set - resume_set)

    skill_coverage = (
        len(matched) / len(job_set) * 100
        if job_set else 0
    )

    return {
        "similarity": round(float(similarity), 2),
        "matched_skills": matched,
        "missing_skills": missing,
        "resume_skills": sorted(resume_set),
        "job_skills": sorted(job_set),
        "skill_coverage": round(skill_coverage, 2),
        "resume_word_count": len(resume_clean.split()),
        "job_word_count": len(job_clean.split())
    }


def generate_suggestions(result):
    """Generate actionable suggestions."""

    suggestions = []

    if result["missing_skills"]:
        suggestions.append(
            "Review the missing job-related skills and add "
            "relevant ones only if you genuinely possess them: "
            + ", ".join(result["missing_skills"])
        )

    if result["similarity"] < 30:
        suggestions.append(
            "Your resume has relatively low text similarity. "
            "Review its experience, projects, and terminology "
            "against the job requirements."
        )
    elif result["similarity"] < 60:
        suggestions.append(
            "Improve alignment by describing relevant projects "
            "and experience using accurate job-related terminology."
        )
    else:
        suggestions.append(
            "Your resume has good text similarity. "
            "Check that your experience clearly demonstrates "
            "the required skills."
        )

    if result["resume_word_count"] < 100:
        suggestions.append(
            "Your resume contains limited text. Consider adding "
            "relevant project and experience details."
        )

    suggestions.append(
        "Use measurable achievements wherever possible, "
        "and never add skills or experience you do not have."
    )

    return suggestions


def create_report(result):
    """Generate a downloadable analysis report."""

    rows = []

    for skill in result["matched_skills"]:
        rows.append({
            "skill": skill,
            "status": "Matched"
        })

    for skill in result["missing_skills"]:
        rows.append({
            "skill": skill,
            "status": "Missing"
        })

    return pd.DataFrame(
        rows,
        columns=["skill", "status"]
    )
