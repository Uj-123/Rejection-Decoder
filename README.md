# 🔍 Rejection Decoder

### Understand Your Resume Gaps Before Applying

Rejection Decoder is a Python-based resume analysis application that compares a candidate's resume with a target job description to identify skill gaps, evaluate project relevance, analyze project evidence, and generate actionable improvement recommendations.

It is designed to help students and job seekers understand how well their resume content aligns with a particular job description before applying.

> **Note:** Rejection Decoder provides heuristic, keyword-based analysis. It does not calculate an actual ATS score, predict recruiter decisions, or identify the real reason for a job rejection.

## 🚀 Features

- 📄 PDF resume upload and text extraction
- 🧹 Resume text cleaning and preprocessing
- 📑 Automatic resume section detection
- 🎯 Resume and job description skill-gap analysis
- ✅ Matched and missing skill identification
- 🧩 Project relevance analysis
- 🔎 Project evidence analysis
- 🛠️ Technical tool and technology detection
- ✍️ Action verb identification
- 📊 Measurable project result detection
- 💡 Job-specific improvement recommendations
- 📥 Downloadable resume analysis report
- 🌙 Modern dark-themed Streamlit interface

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **PDF Processing:** PyPDF
- **Text Processing:** Regular Expressions (Regex), Unicode Normalization
- **Analysis:** Rule-Based Keyword Matching and Skill Detection
- **Testing:** Pytest
- **Development Environment:** PyCharm

## ⚙️ How It Works

1. The user uploads a resume in PDF format.
2. The PDF extractor retrieves readable resume text.
3. The text cleaner normalizes characters, whitespace and bullet points.
4. The section detector identifies sections such as Education, Technical Skills, Projects and Certifications.
5. The analysis engine detects skills in the resume and job description.
6. The skill-gap analyzer identifies matched and missing skills.
7. The project relevance analyzer compares detected project skills with job requirements.
8. The evidence analyzer identifies action verbs, technical tools and measurable results.
9. The pipeline combines the analysis and generates improvement recommendations.
10. The application displays the results and provides a downloadable report.

## 🧠 Analysis Modules

| Module | Responsibility |
|---|---|
| PDF Extractor | Extracts readable text from PDF resumes |
| Text Cleaner | Normalizes and cleans extracted text |
| Section Detector | Identifies resume sections |
| Analysis Engine | Detects skills and calculates skill coverage |
| Project Relevance Analyzer | Compares project skills with job requirements |
| Evidence Analyzer | Identifies action verbs, tools and result evidence |
| Pipeline | Coordinates the complete analysis workflow |

## 📊 Analysis Indicators

**1. Skill Coverage**

Measures the percentage of detected job-description skills that are also detected in the resume.

**2. Project Relevance**

Measures the percentage of detected required skills found in the Projects section.

**3. Project Evidence**

Identifies:
- Action verbs used in project descriptions.
- Technical tools and technologies mentioned.
- Measurable outcomes where detectable.

These indicators are heuristic signals, not validated hiring or ATS scores.

## 📁 Project Structure

```text
PythonProject9/
│
├── rejection_decoder/
│   ├── __init__.py
│   ├── analysis_engine.py
│   ├── evidence_analyzer.py
│   ├── project_relevance_analyzer.py
│   ├── pipeline.py
│   ├── pdf_extractor.py
│   ├── text_cleaner.py
│   ├── section_detector.py
│   │
│   └── test_*.py
│
├── app.py
├── README.md
└── requirements.txt
```

## 💻 Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd YOUR_PROJECT_FOLDER
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment on Windows**

```powershell
.venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

## 🧪 Testing

The project uses Pytest for automated testing.

Run the test suite:

```bash
python -m pytest rejection_decoder -v
```

Tests cover core functionality including:

- Skill detection and skill-gap analysis.
- Resume section detection.
- PDF extraction and validation.
- Text cleaning.
- Project evidence analysis.
- Project relevance analysis.
- End-to-end analysis pipeline.

## 🔮 Future Improvements

- Semantic skill matching using sentence embeddings.
- Advanced NLP-based skill extraction.
- LLM-powered resume improvement suggestions.
- More robust project evidence analysis.
- OCR support for scanned resumes.
- Multiple job-description comparison.
- Improved resume section classification.

## 🎯 Project Objective

This project demonstrates practical application of:

- Python programming.
- Natural Language Processing fundamentals.
- Text preprocessing.
- Rule-based information extraction.
- Software modularization.
- Automated testing.
- Streamlit application development.

## 👩‍💻 Author

**Ujala Yadav**

B.Tech Computer Science & Engineering  
Garden City University, Bengaluru

