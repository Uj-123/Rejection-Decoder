
import pytest

from rejection_decoder.project_relevance_analyzer import (
    analyze_project_relevance,
    generate_project_recommendations
)


def test_project_skill_matching():

    result = analyze_project_relevance(
        "Python and Streamlit chatbot",
        "Python, SQL and Streamlit"
    )

    assert result["matched_skills"] == ["python", "streamlit"]
    assert result["missing_skills"] == ["sql"]


def test_project_relevance_score():

    result = analyze_project_relevance(
        "Python and Streamlit",
        "Python, SQL and Streamlit"
    )

    assert result["relevance_score"] == pytest.approx(66.67, abs=0.01)


def test_empty_project():

    with pytest.raises(ValueError):
        analyze_project_relevance("", "Python and SQL")


def test_empty_job_description():

    with pytest.raises(ValueError):
        analyze_project_relevance("Python project", "")


def test_invalid_project_input():

    with pytest.raises(TypeError):
        analyze_project_relevance(None, "Python")


def test_project_recommendations():

    analysis = {
        "missing_skills": ["rag", "sql"]
    }

    recommendations = generate_project_recommendations(analysis)

    assert len(recommendations) == 2
    assert any("rag" in item for item in recommendations)


def test_no_missing_skills():

    analysis = {
        "missing_skills": []
    }

    recommendations = generate_project_recommendations(analysis)

    assert len(recommendations) == 1
    assert "implementation details" in recommendations[0]
