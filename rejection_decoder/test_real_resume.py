
from rejection_decoder.pdf_extractor import extract_text_from_pdf
from rejection_decoder.text_cleaner import clean_resume_text
from rejection_decoder.section_detector import detect_resume_sections
from rejection_decoder.pipeline import analyze_resume_for_job

# Step 1: Extract PDF text
with open("resume.pdf", "rb") as pdf_file:
    extracted_text = extract_text_from_pdf(pdf_file)

# Step 2: Clean extracted text
cleaned_text = clean_resume_text(extracted_text)

# Step 3: Detect resume sections
sections = detect_resume_sections(cleaned_text)

# Step 4: Define sample job description
job_description = """
Python, SQL, Machine Learning, Generative AI,
LLMs, RAG, Streamlit, Scikit-learn
"""

# Step 5: Analyze resume
result = analyze_resume_for_job(cleaned_text, job_description)

print("\nREAL RESUME ANALYSIS SUCCESSFUL!")

print("\nDETECTED SECTIONS:")
for section in sections:
    print("-", section)

print("\nPROJECT ANALYSIS:")
print(result["project_analysis"])

print("\nEVIDENCE ANALYSIS:")
print(result["evidence_analysis"])

print("\nRECOMMENDATIONS:")
for recommendation in result["recommendations"]:
    print("-", recommendation)
