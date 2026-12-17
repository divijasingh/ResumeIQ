# ResumeIQ – AI-Powered Resume Intelligence & Job Recommendation System

ResumeIQ is an interactive resume analysis web application built using Python and Streamlit. It helps users analyse resumes, identify skills, compare profiles with job descriptions, discover suitable career roles, and receive resume improvement suggestions.

## Live Demo

https://resumeiq-divija.streamlit.app/

## GitHub Repository

https://github.com/divijasingh/ResumeIQ

## Features

- Upload resumes in PDF, DOCX, and TXT formats.
- Extract text from uploaded resumes.
- Identify technical skills using rule-based skill extraction.
- Analyse job descriptions and identify required skills.
- Compare resume skills with job requirements.
- Identify matched and missing skills.
- Perform semantic skill matching using Sentence Transformers.
- Calculate an indicative resume-job compatibility score.
- Recommend suitable job roles.
- Evaluate resume quality using a heuristic scoring system.
- Generate resume improvement suggestions and example bullet points.
- Recommend projects based on target job roles.
- Evaluate skill extraction using a manually labelled CSV dataset.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| Pandas | Data processing |
| Sentence Transformers | Text embeddings |
| Scikit-learn | Similarity calculations and evaluation |
| Regular Expressions | Rule-based skill extraction |

## Project Structure

```text
ResumeIQ/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/divijasingh/ResumeIQ.git
```

### 2. Navigate to the project

```bash
cd ResumeIQ
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## Evaluation Methodology

ResumeIQ includes an evaluation dashboard for assessing skill extraction performance using a manually labelled CSV dataset.

The dataset contains:
- Resume text
- Expected skills

The extracted skills are compared with manually verified expected skills.

Evaluation metrics include:
- Precision
- Recall
- F1-score
- Processing time

The evaluation dashboard assesses skill extraction and does not independently validate job recommendations or hiring outcomes.

## Limitations

- Skill extraction partly depends on a predefined skill dictionary.
- Semantic similarity may produce imperfect matches.
- Resume quality and compatibility scores are heuristic indicators, not industry-standard ATS scores.
- Job recommendations use predefined role requirements rather than live job listings.
- Evaluation results depend on the quality and size of the manually labelled dataset.

ResumeIQ is an educational and portfolio project and is not intended to make automated hiring decisions.

## Future Improvements

- Integrate a larger manually labelled resume dataset.
- Improve skill extraction using advanced NLP and machine learning.
- Introduce a resume-job matching evaluation dataset.
- Integrate live job listing APIs.
- Improve parsing of complex and scanned resumes.
- Add user accounts and resume history.

## Author

**Divija Singh**

Computer Science and Data Science  
Manipal University Jaipur

---

**Project:** ResumeIQ  
**GitHub:** https://github.com/divijasingh/ResumeIQ  
**Live Demo:** https://resumeiq-divija.streamlit.app/
