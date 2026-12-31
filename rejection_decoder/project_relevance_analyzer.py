
from rejection_decoder.analysis_engine import detect_skills, normalize_text


def analyze_project_relevance(project_text, job_description):

    if not isinstance(project_text, str):
        raise TypeError("Project text must be a string.")

    if not isinstance(job_description, str):
        raise TypeError("Job description must be a string.")

    if not normalize_text(project_text):
        raise ValueError("Project text cannot be empty.")

    if not normalize_text(job_description):
        raise ValueError("Job description cannot be empty.")

    # Detect skills in project and job description
    project_skills = detect_skills(project_text)
    required_skills = detect_skills(job_description)

    # Identify matched and missing skills
    matched_skills = [
        skill for skill in required_skills
        if skill in project_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in project_skills
    ]

    total_required = len(required_skills)
    matched_count = len(matched_skills)
    missing_count = len(missing_skills)

    # Calculate skill coverage
    if total_required > 0:
        relevance_score = (matched_count / total_required) * 100
    else:
        relevance_score = 0.0

    return {
        "project_skills": project_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "relevance_score": round(relevance_score, 2),
        "matched_count": matched_count,
        "missing_count": missing_count,
        "total_required_skills": total_required
    }


def generate_project_recommendations(analysis):

    if not isinstance(analysis, dict):
        raise TypeError("Analysis must be a dictionary.")

    if "missing_skills" not in analysis:
        raise ValueError("Analysis must contain missing_skills.")

    missing_skills = analysis["missing_skills"]

    if not isinstance(missing_skills, list):
        raise TypeError("missing_skills must be a list.")

    recommendations = []

    for skill in missing_skills:
        recommendations.append(
            f"Consider demonstrating {skill} "
            "in a relevant project, if you have genuine experience."
        )

    if not recommendations:
        recommendations.append(
            "Your project mentions all detected required skills. "
            "Strengthen the description with implementation details."
        )

    return recommendations
