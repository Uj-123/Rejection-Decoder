
import re


SKILL_ALIASES = {
    "python": ["python"],
    "sql": ["sql", "structured query language"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "generative ai": [
        "generative ai",
        "genai",
        "generative artificial intelligence",
        "gemini api",
        "generative ai agents"
    ],
    "llm": [
        "llm",
        "llms",
        "large language model",
        "large language models"
    ],
    "rag": [
        "rag",
        "retrieval augmented generation",
        "retrieval-augmented generation"
    ],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "scikit-learn": ["scikit-learn", "scikit learn", "sklearn"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch", "pytorch framework"],
    "nlp": ["nlp", "natural language processing"],
    "computer vision": ["computer vision", "opencv"],
    "streamlit": ["streamlit"],
    "git": ["git", "git version control"],
    "github": ["github"],
    "docker": ["docker", "containerization"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure", "microsoft azure"],
    "data analysis": ["data analysis", "data analytics"],
    "data visualization": ["data visualization", "data visualisation"],
    "excel": ["excel", "microsoft excel"],
    "api": ["api", "apis", "application programming interface"],
}


def normalize_text(text):
    """Normalize text for consistent skill detection."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = text.lower()
    text = text.replace("_", " ")
    text = re.sub(r"[-–—]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def contains_keyword(text, keyword):
    """Match complete words or phrases without partial-word false positives."""

    normalized_keyword = normalize_text(keyword)

    pattern = (
        r"(?<!\w)"
        + r"\s+".join(re.escape(word) for word in normalized_keyword.split())
        + r"(?!\w)"
    )

    return re.search(pattern, text) is not None


def detect_skills(text):
    """Detect known technical skills in a resume or job description."""

    normalized = normalize_text(text)

    detected = []

    for skill, aliases in SKILL_ALIASES.items():

        if any(
            contains_keyword(normalized, alias)
            for alias in aliases
        ):
            detected.append(skill)

    return detected


def analyze_skill_gap(resume_text, job_description):
    """Compare resume skills with skills requested in a job description."""

    if not normalize_text(resume_text):
        raise ValueError("Resume text cannot be empty.")

    if not normalize_text(job_description):
        raise ValueError("Job description cannot be empty.")

    resume_skills = detect_skills(resume_text)
    required_skills = detect_skills(job_description)

    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    if required_skills:
        coverage_score = (
            len(matched_skills) / len(required_skills)
        ) * 100
    else:
        coverage_score = 0.0

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "coverage_score": round(coverage_score, 2),
        "total_required_skills": len(required_skills),
        "matched_count": len(matched_skills),
        "missing_count": len(missing_skills),
    }


def generate_recommendations(skill_analysis):
    """Generate practical recommendations from detected skill gaps."""

    recommendations = []

    for skill in skill_analysis["missing_skills"]:
        recommendations.append(
            f"Consider learning and demonstrating {skill} "
            "through a relevant hands-on project."
        )

    if not recommendations:
        recommendations.append(
            "All detected required skills are represented in your resume. "
            "Improve your project descriptions with measurable outcomes."
        )

    return recommendations
