
from rejection_decoder.analysis_engine import analyze_skill_gap
from rejection_decoder.section_detector import detect_resume_sections

from rejection_decoder.evidence_analyzer import (
    analyze_project_evidence,
    generate_evidence_recommendations
)

from rejection_decoder.project_relevance_analyzer import (
    analyze_project_relevance
)


def analyze_resume_for_job(resume_text, job_description):

    # Validate inputs
    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    if not isinstance(job_description, str):
        raise TypeError("Job description must be a string.")

    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    # 1. Analyze skill gaps
    skill_analysis = analyze_skill_gap(
        resume_text,
        job_description
    )

    # 2. Detect resume sections
    sections = detect_resume_sections(resume_text)

    project_text = sections.get("projects", "")

    # 3. Analyze project evidence and relevance
    if project_text:

        evidence_analysis = analyze_project_evidence(
            project_text
        )

        project_analysis = analyze_project_relevance(
            project_text,
            job_description
        )

    else:

        evidence_analysis = {
            "action_verbs_found": [],
            "action_verb_count": 0,
            "technical_tools_found": [],
            "technical_tool_count": 0,
            "project_evidence_found": [],
            "has_project_evidence": False,
            "result_evidence": [],
            "has_measurable_results": False
        }

        project_analysis = {
            "project_skills": [],
            "required_skills": [],
            "matched_skills": [],
            "missing_skills": [],
            "relevance_score": 0.0,
            "matched_count": 0,
            "missing_count": 0,
            "total_required_skills": 0
        }

    # 4. Generate recommendations
    recommendations = []

    for skill in skill_analysis["missing_skills"]:
        recommendations.append(
            f"Consider developing practical experience with {skill} "
            "and include genuine evidence in your resume."
        )

    if not project_text:
        recommendations.append(
            "Add a Projects section describing your relevant "
            "technical projects and implementation details."
        )
    else:
        recommendations.extend(
            generate_evidence_recommendations(evidence_analysis)
        )

    # Remove exact duplicate recommendations
    recommendations = list(dict.fromkeys(recommendations))

    # 5. Return complete analysis
    return {
        "skill_analysis": skill_analysis,
        "evidence_analysis": evidence_analysis,
        "project_analysis": project_analysis,
        "recommendations": recommendations
    }
