
import pytest

from rejection_decoder.analysis_engine import (
    normalize_text,
    detect_skills,
    analyze_skill_gap,
    generate_recommendations
)


def test_normalize_text():

    result = normalize_text("Generative-AI  Python")

    assert result == "generative ai python"


def test_detect_skills():

    text = "Python, SQL, Machine Learning and Streamlit"

    result = detect_skills(text)

    assert "python" in result
    assert "sql" in result
    assert "machine learning" in result
    assert "streamlit" in result


def test_detect_skills_avoids_partial_matches():

    result = detect_skills("The word pythonista is present.")

    assert "python" not in result


def test_analyze_skill_gap():

    resume = "Python and Streamlit"

    job = "Python, SQL and Streamlit"

    result = analyze_skill_gap(resume, job)

    assert "python" in result["matched_skills"]
    assert "streamlit" in result["matched_skills"]
    assert "sql" in result["missing_skills"]
    assert result["coverage_score"] == pytest.approx(66.67, abs=0.01)


def test_empty_resume():

    with pytest.raises(ValueError):
        analyze_skill_gap("", "Python and SQL")


def test_empty_job_description():

    with pytest.raises(ValueError):
        analyze_skill_gap("Python and SQL", "")


def test_generate_recommendations():

    analysis = {
        "missing_skills": ["rag", "sql"]
    }

    result = generate_recommendations(analysis)

    assert len(result) == 2
    assert any("rag" in item for item in result)
    assert any("sql" in item for item in result)
