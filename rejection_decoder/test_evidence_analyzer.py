
import pytest

from rejection_decoder.evidence_analyzer import (
    analyze_project_evidence,
    generate_evidence_recommendations
)


def test_project_evidence_detection():
    text = """
    Developed an AI chatbot using Python and Streamlit.
    Integrated Gemini API for responses.
    """

    result = analyze_project_evidence(text)

    assert result["has_project_evidence"] is True
    assert "developed" in result["action_verbs_found"]
    assert "python" in result["technical_tools_found"]
    assert "streamlit" in result["technical_tools_found"]


def test_measurable_results_detection():
    text = """
    Developed a project that processed 500 records
    and improved performance by 20%.
    """

    result = analyze_project_evidence(text)

    assert result["has_measurable_results"] is True
    assert len(result["result_evidence"]) > 0


def test_empty_text():
    with pytest.raises(ValueError):
        analyze_project_evidence("")


def test_invalid_input():
    with pytest.raises(TypeError):
        analyze_project_evidence(None)


def test_evidence_recommendations():
    analysis = {
        "has_project_evidence": False,
        "action_verb_count": 0,
        "technical_tool_count": 0,
        "has_measurable_results": False
    }

    recommendations = generate_evidence_recommendations(analysis)

    assert len(recommendations) == 4
