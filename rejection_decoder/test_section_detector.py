
import pytest

from rejection_decoder.section_detector import detect_resume_sections


def test_detect_standard_sections():

    resume = """
    Ujala Yadav
    Professional Summary
    Aspiring AI Engineer

    Education
    B.Tech Computer Science

    Technical Skills
    Python, SQL

    Projects
    Developed a Python chatbot.

    Certifications
    Google GenAI Certificate
    """

    result = detect_resume_sections(resume)

    assert "header" in result
    assert "professional_summary" in result
    assert "education" in result
    assert "technical_skills" in result
    assert "projects" in result
    assert "certifications" in result


def test_detect_uppercase_heading():

    resume = """
    TECHNICAL SKILLS:
    Python, SQL
    """

    result = detect_resume_sections(resume)

    assert "technical_skills" in result
    assert "Python, SQL" in result["technical_skills"]


def test_detect_heading_with_extra_spaces():

    resume = """
    Technical    Skills
    Python, SQL
    """

    result = detect_resume_sections(resume)

    assert "technical_skills" in result


def test_empty_resume():

    with pytest.raises(ValueError):
        detect_resume_sections("")


def test_invalid_input():

    with pytest.raises(TypeError):
        detect_resume_sections(None)


def test_preserve_project_content():

    resume = """
    Projects
    Developed a chatbot using Python.
    Integrated Streamlit.
    """

    result = detect_resume_sections(resume)

    assert "Developed a chatbot using Python." in result["projects"]
    assert "Integrated Streamlit." in result["projects"]
