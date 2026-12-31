
import pytest

from rejection_decoder.text_cleaner import clean_resume_text


def test_empty_text():
    with pytest.raises(ValueError):
        clean_resume_text("")


def test_invalid_input():
    with pytest.raises(TypeError):
        clean_resume_text(None)


def test_bullet_normalization():
    text = "Skills:\n• Python\n▪ SQL\n● Machine Learning"

    result = clean_resume_text(text)

    assert "- Python" in result
    assert "- SQL" in result
    assert "- Machine Learning" in result


def test_line_endings():
    text = "Python\r\nSQL\rMachine Learning"

    result = clean_resume_text(text)

    assert result == "Python\nSQL\nMachine Learning"


def test_excessive_blank_lines():
    text = "Python\n\n\n\nSQL"

    result = clean_resume_text(text)

    assert result == "Python\n\nSQL"


def test_preserve_normal_content():
    text = "  Python Developer  \n  Built an AI project  "

    result = clean_resume_text(text)

    assert result == "Python Developer\nBuilt an AI project"


def test_invisible_characters():
    text = "Python\u200b Developer"

    result = clean_resume_text(text)

    assert result == "Python Developer"
