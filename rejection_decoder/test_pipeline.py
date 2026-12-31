
import pytest

from rejection_decoder.pipeline import analyze_resume_for_job


JOB_DESCRIPTION = """
Looking for Python, SQL, Machine Learning,
Generative AI, RAG and Streamlit.
"""


def test_pipeline_returns_all_analysis_sections():

    resume = """
    Professional Summary
    Aspiring AI Engineer with Python knowledge.

    Education
    B.Tech Computer Science.

    Technical Skills
    Python, Streamlit, Pandas.

    Projects
    Developed a Python chatbot using Streamlit.
    """

    result = analyze_resume_for_job(
        resume,
        JOB_DESCRIPTION
    )

    assert "skill_analysis" in result
    assert "evidence_analysis" in result
    assert "project_analysis" in result
    assert "recommendations" in result


def test_pipeline_detects_project_skills():

    resume = """
    Projects
    Developed a Python chatbot using Streamlit.
    """

    result = analyze_resume_for_job(
        resume,
        JOB_DESCRIPTION
    )

    assert "python" in result["project_analysis"]["project_skills"]
    assert "streamlit" in result["project_analysis"]["project_skills"]


def test_pipeline_handles_missing_projects():

    resume = """
    Professional Summary
    Aspiring AI Engineer.

    Education
    B.Tech Computer Science.

    Technical Skills
    Python, SQL.
    """

    result = analyze_resume_for_job(
        resume,
        JOB_DESCRIPTION
    )

    assert result["project_analysis"]["project_skills"] == []
    assert result["evidence_analysis"]["has_project_evidence"] is False

    assert any(
        "Projects section" in recommendation
        for recommendation in result["recommendations"]
    )


def test_pipeline_rejects_empty_resume():

    with pytest.raises(ValueError):
        analyze_resume_for_job("", JOB_DESCRIPTION)


def test_pipeline_rejects_invalid_resume():

    with pytest.raises(TypeError):
        analyze_resume_for_job(None, JOB_DESCRIPTION)


def test_pipeline_rejects_empty_job_description():

    with pytest.raises(ValueError):
        analyze_resume_for_job(
            "Projects\nDeveloped a Python chatbot.",
            ""
        )
