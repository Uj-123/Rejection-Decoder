
import re


SECTION_HEADINGS = {
    "professional_summary": [
        "professional summary",
        "summary",
        "profile summary",
        "career summary",
        "professional profile"
    ],
    "education": [
        "education",
        "academic background",
        "academic qualifications",
        "educational qualifications"
    ],
    "technical_skills": [
        "technical skills",
        "skills",
        "technical expertise",
        "key skills",
        "core competencies"
    ],
    "projects": [
        "projects",
        "academic projects",
        "personal projects",
        "key projects",
        "technical projects"
    ],
    "certifications": [
        "certifications & professional development",
        "certifications and professional development",
        "certifications",
        "professional development",
        "courses and certifications"
    ],
    "additional_information": [
        "additional information",
        "other information",
        "additional details",
        "languages",
        "achievements"
    ]
}


def normalize_heading(line):
    """Normalize a possible resume section heading."""

    line = line.strip().lower()

    # Remove common heading punctuation
    line = re.sub(r"[:\-–—]+$", "", line)

    # Normalize whitespace
    line = re.sub(r"\s+", " ", line)

    return line.strip()


def detect_resume_sections(text):

    if not isinstance(text, str):
        raise TypeError("Resume text must be a string.")

    if not text.strip():
        raise ValueError("Resume text cannot be empty.")

    sections = {"header": ""}
    heading_lookup = {}

    # Create heading-to-section mapping
    for section_name, headings in SECTION_HEADINGS.items():
        for heading in headings:
            heading_lookup[normalize_heading(heading)] = section_name

    current_section = "header"

    for line in text.splitlines():

        cleaned_line = line.strip()

        if not cleaned_line:
            continue

        normalized_line = normalize_heading(cleaned_line)

        # Check whether the line is a section heading
        if normalized_line in heading_lookup:

            current_section = heading_lookup[normalized_line]

            # Preserve existing content if heading appears again
            sections.setdefault(current_section, "")

            continue

        # Add content to the current section
        sections[current_section] = (
            sections.get(current_section, "") + cleaned_line + "\n"
        )

    return {
        section: content.strip()
        for section, content in sections.items()
    }
