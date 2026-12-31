
import re
import unicodedata


def clean_resume_text(text):

    if not isinstance(text, str):
        raise TypeError("Resume text must be a string.")

    if not text.strip():
        raise ValueError("Resume text cannot be empty.")

    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Remove invisible formatting characters
    text = text.replace("\u200b", "")
    text = text.replace("\ufeff", "")

    # Normalize unusual spaces
    text = text.replace("\xa0", " ")

    # Normalize bullet characters
    bullet_chars = ["•", "▪", "●", "◦", "‣", "⁃"]

    for bullet in bullet_chars:
        text = text.replace(bullet, "-")

    # Replace unusual control character
    text = text.replace("\x7f", "-")

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Clean each line separately to preserve structure
    cleaned_lines = []

    for line in text.split("\n"):

        # Remove unnecessary spaces and tabs
        line = re.sub(r"[ \t]+", " ", line)

        # Remove spaces around line edges
        line = line.strip()

        cleaned_lines.append(line)

    text = "\n".join(cleaned_lines)

    # Limit excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
