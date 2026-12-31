
import re


ACTION_VERBS = [
    "built", "developed", "created", "implemented",
    "designed", "trained", "deployed", "integrated",
    "automated", "analyzed", "optimized", "evaluated",
    "engineered", "tested", "generated", "processed",
    "classified", "predicted", "visualized"
]


# Canonical tool names and common resume variations
TECHNICAL_TOOLS = {
    "python": [r"\bpython\b"],
    "sql": [r"\bsql\b"],
    "streamlit": [r"\bstreamlit\b"],
    "pandas": [r"\bpandas\b"],
    "numpy": [r"\bnumpy\b"],
    "scikit-learn": [
        r"\bscikit[\s-]?learn\b",
        r"\bsklearn\b"
    ],
    "tensorflow": [r"\btensorflow\b"],
    "pytorch": [r"\bpytorch\b"],
    "opencv": [
        r"\bopencv\b",
        r"\bopencv-python\b"
    ],
    "github": [r"\bgithub\b"],
    "git": [r"\bgit\b"],
    "api": [r"\bapis?\b"],
    "rag": [r"\brag\b", r"\bretrieval augmented generation\b"],
    "llm": [r"\bllms?\b", r"\blarge language models?\b"],
    "gemini": [r"\bgemini\b"],
    "machine learning": [r"\bmachine learning\b"]
}


RESULT_PATTERNS = [
    r"\b\d+(?:\.\d+)?\s*%",
    r"\b\d+\+?\s*(?:users|records|customers|projects|hours|days)\b",
    r"\b\d+(?:\.\d+)?\s*(?:ms|milliseconds|seconds|minutes|hours)\b"
]


def find_matches(patterns, text):
    """Return unique matching terms while preserving their order."""
    found = []

    for pattern in patterns:
        if re.search(pattern, text, re.IGNORECASE):
            found.append(pattern)

    return found


def analyze_project_evidence(resume_text):

    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    text = resume_text.strip()

    if not text:
        raise ValueError("Resume text cannot be empty.")

    lower_text = text.lower()

    # Detect action verbs
    action_verbs_found = [
        verb for verb in ACTION_VERBS
        if re.search(
            r"\b" + re.escape(verb) + r"\b",
            lower_text
        )
    ]

    # Detect technical tools and their common variations
    technical_tools_found = []

    for tool, patterns in TECHNICAL_TOOLS.items():
        if any(
            re.search(pattern, lower_text, re.IGNORECASE)
            for pattern in patterns
        ):
            technical_tools_found.append(tool)

    # Detect measurable outcomes
    result_evidence = []

    for pattern in RESULT_PATTERNS:
        matches = re.findall(pattern, lower_text)
        result_evidence.extend(matches)

    result_evidence = list(dict.fromkeys(result_evidence))

    # Detect project-related evidence
    project_keywords = [
        "project",
        "developed",
        "built",
        "implemented",
        "created",
        "designed"
    ]

    project_evidence = [
        keyword for keyword in project_keywords
        if re.search(
            r"\b" + re.escape(keyword) + r"\b",
            lower_text
        )
    ]

    return {
        "action_verbs_found": action_verbs_found,
        "action_verb_count": len(action_verbs_found),

        "technical_tools_found": technical_tools_found,
        "technical_tool_count": len(technical_tools_found),

        "project_evidence_found": project_evidence,
        "has_project_evidence": bool(project_evidence),

        "result_evidence": result_evidence,
        "has_measurable_results": bool(result_evidence)
    }


def generate_evidence_recommendations(analysis):

    recommendations = []

    if not analysis["has_project_evidence"]:
        recommendations.append(
            "Add practical project descriptions to demonstrate implementation."
        )

    if analysis["action_verb_count"] < 2:
        recommendations.append(
            "Use more specific action verbs to describe your contributions."
        )

    if analysis["technical_tool_count"] < 2:
        recommendations.append(
            "Mention relevant technical tools and technologies used in your projects."
        )

    if not analysis["has_measurable_results"]:
        recommendations.append(
            "Where accurate, include measurable project outcomes."
        )

    if not recommendations:
        recommendations.append(
            "Your resume contains project implementation evidence. "
            "Review descriptions for technical depth and clarity."
        )

    return recommendations
