
import streamlit as st

from rejection_decoder.pdf_extractor import extract_text_from_pdf
from rejection_decoder.text_cleaner import clean_resume_text
from rejection_decoder.section_detector import detect_resume_sections
from rejection_decoder.pipeline import analyze_resume_for_job


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Rejection Decoder",
    page_icon="🔍",
    layout="wide"
)


# CUSTOM UI THEME

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: linear-gradient(
        135deg,
        #0b1020 0%,
        #111827 55%,
        #17132b 100%
    );
    color: #f8fafc;
}

/* Main content width */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Main headings */
h1 {
    font-size: 3rem !important;
    font-weight: 800 !important;
    background: linear-gradient(
        90deg,
        #a78bfa,
        #38bdf8
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

h2, h3 {
    color: #e2e8f0 !important;
    font-weight: 700 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: rgba(30, 41, 59, 0.75);
    border: 1px solid rgba(139, 92, 246, 0.3);
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.2);
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #c4b5fd;
    font-weight: 800;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        90deg,
        #7c3aed,
        #2563eb
    );
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.5rem;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    border: 1px solid #a78bfa;
    transform: translateY(-2px);
}

/* Text area and uploader */
[data-testid="stTextArea"] textarea {
    background: #1e293b;
    border: 1px solid #475569;
    border-radius: 12px;
    color: white;
}

[data-testid="stFileUploader"] {
    background: rgba(30, 41, 59, 0.65);
    border: 1px dashed #8b5cf6;
    border-radius: 14px;
    padding: 12px;
}

/* Expanders */
[data-testid="stExpander"] {
    background: rgba(30, 41, 59, 0.55);
    border: 1px solid #334155;
    border-radius: 12px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0b1120;
    border-right: 1px solid #334155;
}

/* Divider */
hr {
    border-color: #334155 !important;
}

/* Info messages */
[data-testid="stAlert"] {
    border-radius: 12px;
}


/* Upload container */
[data-testid="stFileUploader"] {
    background: linear-gradient(135deg, #1e1b3a, #172554) !important;
    border: 1px solid #7c3aed !important;
    border-radius: 18px !important;
    padding: 20px !important;
}

/* Upload dropzone */
[data-testid="stFileUploaderDropzone"] {
    background: #171d32 !important;
    border: 1px dashed #8b5cf6 !important;
    border-radius: 14px !important;
}

/* Upload button */
[data-testid="stFileUploaderDropzone"] button {
    background: #7c3aed !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
}

/* Job description box */
[data-testid="stTextArea"] textarea {
    background: #171d32 !important;
    color: #f8fafc !important;
    border: 1px solid #64748b !important;
    border-radius: 14px !important;
    padding: 16px !important;
}

/* Input focus effect */
[data-testid="stTextArea"] textarea:focus {
    border: 1px solid #a78bfa !important;
    box-shadow: 0 0 0 2px rgba(124, 58, 237, 0.2) !important;
}

/* Input labels */
[data-testid="stFileUploader"] label,
[data-testid="stTextArea"] label {
    color: #e2e8f0 !important;
    font-weight: 600 !important;
}


</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

DISPLAY_NAMES = {
    "python": "Python",
    "sql": "SQL",
    "rag": "RAG",
    "llm": "LLM",
    "api": "API",
    "generative ai": "Generative AI",
    "machine learning": "Machine Learning",
    "scikit-learn": "Scikit-learn",
    "opencv": "OpenCV",
    "pytorch": "PyTorch",
    "tensorflow": "TensorFlow",
    "github": "GitHub",
    "nlp": "NLP",
    "numpy": "NumPy",
    "pandas": "Pandas",
    "streamlit": "Streamlit",
    "gemini": "Gemini"
}


def format_skill(skill):
    return DISPLAY_NAMES.get(skill.lower(), skill.title())


def format_skill_list(skills):
    return ", ".join(format_skill(skill) for skill in skills)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🔍 Rejection Decoder")

st.subheader("Understand your resume gaps before applying.")

st.write(
    "Upload your resume and compare it with a job description "
    "to identify skill gaps, project relevance and improvement areas."
)

st.info(
    "This tool provides heuristic, keyword-based resume analysis. "
    "It does not predict actual recruiter decisions or calculate "
    "a real ATS score."
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("🔍 Rejection Decoder")

    st.markdown("### How it works")

    st.write("1. Upload your resume PDF")
    st.write("2. Paste the job description")
    st.write("3. Click Analyze Resume")
    st.write("4. Review your results")

    st.divider()

    st.markdown("### Analysis features")

    st.write("- Skill gap analysis")
    st.write("- Project relevance")
    st.write("- Project evidence")
    st.write("- Improvement recommendations")
    st.write("- Downloadable report")

    st.divider()

    st.caption(
        "Built to help candidates identify resume improvement areas."
    )


# --------------------------------------------------
# INPUT SECTION
# --------------------------------------------------

st.header("Upload Your Details")

resume_file = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"],
    help="Upload a text-based PDF resume."
)

job_description = st.text_area(
    "Paste the job description",
    height=220,
    placeholder="Paste the complete job description here..."
)


# --------------------------------------------------
# ANALYSIS
# --------------------------------------------------

if st.button("🔍 Analyze Resume", type="primary"):

    if resume_file is None:

        st.warning("Please upload your resume PDF.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            with st.spinner("Analyzing your resume..."):

                resume_file.seek(0)

                # Extract PDF text
                extracted_text = extract_text_from_pdf(resume_file)

                # Clean extracted text
                cleaned_text = clean_resume_text(extracted_text)

                # Detect resume sections
                sections = detect_resume_sections(cleaned_text)

                # Run analysis pipeline
                result = analyze_resume_for_job(
                    cleaned_text,
                    job_description
                )

            st.success("Resume analysis completed successfully!")

            skill = result["skill_analysis"]
            evidence = result["evidence_analysis"]
            project = result["project_analysis"]
            recommendations = result["recommendations"]

            # --------------------------------------------------
            # ANALYSIS OVERVIEW
            # --------------------------------------------------

            st.divider()
            st.header("📊 Analysis Overview")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Skill Coverage",
                    f'{skill["coverage_score"]:.2f}%'
                )

            with col2:
                st.metric(
                    "Project Skill Coverage",
                    f'{project["relevance_score"]:.2f}%'
                )

            with col3:
                st.metric(
                    "Required Skills",
                    skill["total_required_skills"]
                )

            st.caption(
                "These indicators measure detected keyword coverage, "
                "not actual ATS performance or hiring probability."
            )

            # --------------------------------------------------
            # SKILL GAP ANALYSIS
            # --------------------------------------------------

            st.divider()
            st.header("1. Skill Gap Analysis")

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("✅ Matched Skills")

                if skill["matched_skills"]:

                    for item in skill["matched_skills"]:
                        st.success(format_skill(item))

                else:
                    st.info("No matching skills detected.")

            with col2:

                st.subheader("⚠️ Missing Skills")

                if skill["missing_skills"]:

                    for item in skill["missing_skills"]:
                        st.warning(format_skill(item))

                else:
                    st.success("No missing required skills detected.")

            # --------------------------------------------------
            # PROJECT RELEVANCE
            # --------------------------------------------------

            st.divider()
            st.header("2. Project Relevance Analysis")

            if project["total_required_skills"] == 0:

                st.info(
                    "No recognized required skills were detected "
                    "in the job description."
                )

            elif not project["project_skills"]:

                st.warning(
                    "No project skills were detected. "
                    "Check whether your resume contains a Projects section."
                )

            else:

                st.metric(
                    "Project Skill Coverage",
                    f'{project["relevance_score"]:.2f}%'
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Matched Project Skills",
                        project["matched_count"]
                    )

                with col2:
                    st.metric(
                        "Missing Project Skills",
                        project["missing_count"]
                    )

                st.markdown("**Skills found in project descriptions**")

                st.write(
                    format_skill_list(project["project_skills"])
                )

                st.markdown("**Skills matching the job description**")

                if project["matched_skills"]:
                    st.success(
                        format_skill_list(project["matched_skills"])
                    )
                else:
                    st.info("No matching project skills detected.")

            # --------------------------------------------------
            # PROJECT EVIDENCE
            # --------------------------------------------------

            st.divider()
            st.header("3. Project Evidence Analysis")

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Action Verbs Detected",
                    evidence["action_verb_count"]
                )

                st.write(
                    ", ".join(evidence["action_verbs_found"])
                    or "None detected"
                )

            with col2:

                st.metric(
                    "Technical Tools Detected",
                    evidence["technical_tool_count"]
                )

                st.write(
                    format_skill_list(
                        evidence["technical_tools_found"]
                    )
                    or "None detected"
                )

            st.markdown("**Measurable Results**")

            if evidence["has_measurable_results"]:

                for item in evidence["result_evidence"]:
                    st.success(item)

            else:

                st.info(
                    "No measurable results detected. "
                    "Add genuine project outcomes where available."
                )

            # --------------------------------------------------
            # RECOMMENDATIONS
            # --------------------------------------------------

            st.divider()
            st.header("4. Improvement Recommendations")

            if recommendations:

                for index, recommendation in enumerate(
                    recommendations,
                    start=1
                ):

                    st.markdown(
                        f"**{index}.** {recommendation}"
                    )

            else:

                st.success(
                    "No improvement recommendations generated."
                )

            # --------------------------------------------------
            # RESUME SECTIONS
            # --------------------------------------------------

            st.divider()
            st.header("5. Resume Sections Detected")

            for section_name, content in sections.items():

                display_name = section_name.replace(
                    "_", " "
                ).title()

                with st.expander(display_name):

                    st.write(
                        content if content else "No content detected."
                    )

            # --------------------------------------------------
            # DOWNLOAD REPORT
            # --------------------------------------------------

            st.divider()
            st.header("6. Download Analysis Report")

            report = f"""
REJECTION DECODER
RESUME ANALYSIS REPORT
===========================================

DISCLAIMER
----------
This report contains heuristic keyword-based indicators.
It is not an actual ATS score or a prediction of recruiter decisions.

SKILL ANALYSIS
--------------
Skill Coverage: {skill["coverage_score"]}%

Total Required Skills: {skill["total_required_skills"]}
Matched Skills: {skill["matched_count"]}
Missing Skills: {skill["missing_count"]}

Matched Skills:
{format_skill_list(skill["matched_skills"]) or "None"}

Missing Skills:
{format_skill_list(skill["missing_skills"]) or "None"}

PROJECT RELEVANCE
-----------------
Project Skill Coverage: {project["relevance_score"]}%

Project Skills:
{format_skill_list(project["project_skills"]) or "None"}

Matched Project Skills:
{format_skill_list(project["matched_skills"]) or "None"}

Missing Project Skills:
{format_skill_list(project["missing_skills"]) or "None"}

PROJECT EVIDENCE
----------------
Action Verbs:
{", ".join(evidence["action_verbs_found"]) or "None"}

Technical Tools:
{format_skill_list(evidence["technical_tools_found"]) or "None"}

Measurable Results:
{", ".join(evidence["result_evidence"]) or "None detected"}

IMPROVEMENT RECOMMENDATIONS
---------------------------
""" + "\n".join(
                f"{index}. {item}"
                for index, item in enumerate(
                    recommendations,
                    start=1
                )
            )

            st.download_button(
                label="📥 Download Analysis Report",
                data=report,
                file_name="rejection_decoder_report.txt",
                mime="text/plain"
            )

            with st.expander("View Extracted Resume Text"):

                st.text(cleaned_text)

            st.divider()

            st.caption(
                "Rejection Decoder | Resume Analysis and Improvement Tool"
            )

        except Exception as error:

            st.error(f"Analysis failed: {error}")
