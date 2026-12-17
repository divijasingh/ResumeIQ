
import streamlit as st
import fitz
import re
import pandas as pd
import time

from io import BytesIO
from docx import Document
from sentence_transformers import SentenceTransformer, util
from sklearn.metrics import precision_score, recall_score, f1_score


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ResumeIQ",
    page_icon="📄",
    layout="wide"
)

st.title("📄 ResumeIQ")

st.subheader(
    "AI-Powered Resume Intelligence & Job Recommendation System"
)

st.write(
    "Analyze your resume, identify skills, compare job requirements, "
    "discover suitable career opportunities and improve your resume."
)

st.divider()


# =====================================================
# 2. SKILL DATABASE
# =====================================================

SKILL_ALIASES = {
    "Python": ["python"],
    "Java": ["java"],
    "C++": ["c++"],
    "C#": ["c#"],
    "SQL": ["sql", "structured query language"],
    "MySQL": ["mysql"],
    "PostgreSQL": ["postgresql", "postgres"],
    "HTML": ["html"],
    "CSS": ["css"],
    "JavaScript": ["javascript", "js"],
    "React": ["react", "react.js"],
    "Node.js": ["node.js", "nodejs"],
    "Machine Learning": ["machine learning"],
    "Deep Learning": ["deep learning"],
    "NLP": ["nlp", "natural language processing"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Data Visualization": ["data visualization"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Excel": ["excel", "microsoft excel"],
    "Git": ["git"],
    "GitHub": ["github"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure"],
    "Docker": ["docker"],
    "Statistics": ["statistics", "statistical analysis"],
    "Data Structures": ["data structures"],
    "Algorithms": ["algorithms"],
    "Computer Vision": ["computer vision"],
    "Artificial Intelligence": ["artificial intelligence"],
    "Flask": ["flask"],
    "Django": ["django"],
    "FastAPI": ["fastapi"],
    "MongoDB": ["mongodb"],
    "SQLite": ["sqlite"],
    "Postman": ["postman"],
    "Linux": ["linux"],
    "Kubernetes": ["kubernetes"],
    "Spark": ["apache spark", "spark"],
    "Matplotlib": ["matplotlib"],
    "Seaborn": ["seaborn"],
    "Probability": ["probability"],
    "Exploratory Data Analysis": [
        "exploratory data analysis", "eda"
    ]
}


# =====================================================
# 3. JOB ROLE DATABASE
# =====================================================

JOB_ROLES = {
    "Data Scientist": [
        "Python", "SQL", "Machine Learning",
        "Statistics", "Pandas", "NumPy",
        "Scikit-learn", "Data Visualization",
        "Deep Learning"
    ],

    "Data Analyst": [
        "SQL", "Python", "Excel",
        "Power BI", "Tableau", "Statistics",
        "Data Analysis", "Data Visualization"
    ],

    "Machine Learning Engineer": [
        "Python", "Machine Learning",
        "Deep Learning", "TensorFlow",
        "PyTorch", "Scikit-learn",
        "Docker", "Git"
    ],

    "AI Engineer": [
        "Python", "Artificial Intelligence",
        "Machine Learning", "Deep Learning",
        "NLP", "TensorFlow", "PyTorch"
    ],

    "Software Engineer": [
        "Python", "Java", "C++",
        "Data Structures", "Algorithms",
        "SQL", "Git", "GitHub"
    ],

    "Frontend Developer": [
        "HTML", "CSS", "JavaScript",
        "React", "Git"
    ],

    "Backend Developer": [
        "Python", "Java", "SQL",
        "MySQL", "PostgreSQL", "Node.js",
        "Django", "Flask", "FastAPI",
        "MongoDB", "Git"
    ],

    "Cloud Engineer": [
        "AWS", "Azure", "Linux",
        "Docker", "Kubernetes",
        "Python", "Git"
    ]
}


# =====================================================
# 4. ROLE-BASED PROJECT IDEAS
# =====================================================

PROJECT_IDEAS = {
    "Data Scientist": [
        {
            "title": "Customer Churn Prediction",
            "description": (
                "Analyse customer data and develop a machine "
                "learning model to identify customers at risk "
                "of leaving a service."
            ),
            "technologies": "Python, Pandas, Scikit-learn, SQL",
            "learning": "Classification, feature engineering and model evaluation"
        },
        {
            "title": "Sales Forecasting System",
            "description": (
                "Analyse historical sales data and build a "
                "forecasting model to estimate future sales."
            ),
            "technologies": "Python, Pandas, NumPy, Matplotlib",
            "learning": "Exploratory data analysis and predictive modelling"
        }
    ],

    "Data Analyst": [
        {
            "title": "Business Sales Dashboard",
            "description": (
                "Analyse sales records and create an interactive "
                "dashboard showing revenue, product performance "
                "and business trends."
            ),
            "technologies": "SQL, Excel, Power BI",
            "learning": "Data cleaning, SQL queries and visualisation"
        },
        {
            "title": "Student Performance Analysis",
            "description": (
                "Explore academic data to identify patterns "
                "between attendance, study hours and performance."
            ),
            "technologies": "Python, Pandas, SQL, Tableau",
            "learning": "Exploratory data analysis and reporting"
        }
    ],

    "Machine Learning Engineer": [
        {
            "title": "Movie Recommendation System",
            "description": (
                "Build a recommendation engine that suggests "
                "movies based on user preferences and ratings."
            ),
            "technologies": "Python, Pandas, Scikit-learn",
            "learning": "Recommendation algorithms and model evaluation"
        },
        {
            "title": "Image Classification Application",
            "description": (
                "Train and evaluate an image classification "
                "model and provide a simple prediction interface."
            ),
            "technologies": "Python, TensorFlow, NumPy",
            "learning": "Neural networks and image preprocessing"
        }
    ],

    "AI Engineer": [
        {
            "title": "AI Document Assistant",
            "description": (
                "Build an application that extracts information "
                "from documents and answers questions about them."
            ),
            "technologies": "Python, NLP, FastAPI",
            "learning": "Text processing, embeddings and application APIs"
        },
        {
            "title": "Sentiment Analysis Application",
            "description": (
                "Analyse customer reviews and classify their "
                "sentiment as positive, negative or neutral."
            ),
            "technologies": "Python, NLP, Scikit-learn",
            "learning": "Text classification and feature extraction"
        }
    ],

    "Software Engineer": [
        {
            "title": "Task Management Application",
            "description": (
                "Build an application where users can create, "
                "update, delete and organise tasks."
            ),
            "technologies": "Python, React, SQL, FastAPI",
            "learning": "CRUD operations, APIs and database design"
        },
        {
            "title": "Online Coding Practice Platform",
            "description": (
                "Create a platform where users can browse "
                "programming questions and track their progress."
            ),
            "technologies": "Python, JavaScript, SQL",
            "learning": "Data structures, backend development and authentication"
        }
    ],

    "Frontend Developer": [
        {
            "title": "Personal Portfolio Website",
            "description": (
                "Create a responsive portfolio displaying "
                "projects, technical skills and contact information."
            ),
            "technologies": "HTML, CSS, JavaScript, React",
            "learning": "Responsive design and frontend development"
        },
        {
            "title": "Weather Dashboard",
            "description": (
                "Build a dashboard that displays weather "
                "information using an external API."
            ),
            "technologies": "HTML, CSS, JavaScript, React",
            "learning": "API integration and user interface development"
        }
    ],

    "Backend Developer": [
        {
            "title": "Student Management API",
            "description": (
                "Develop an API to manage student records, "
                "course details and academic information."
            ),
            "technologies": "Python, FastAPI, PostgreSQL",
            "learning": "REST APIs, database operations and validation"
        },
        {
            "title": "E-commerce Backend",
            "description": (
                "Create backend functionality for products, "
                "user accounts, carts and orders."
            ),
            "technologies": "Python, Django, MySQL",
            "learning": "Authentication, CRUD and database design"
        }
    ],

    "Cloud Engineer": [
        {
            "title": "Cloud File Storage Application",
            "description": (
                "Create an application that stores and retrieves "
                "files using a cloud storage service."
            ),
            "technologies": "Python, AWS, Git",
            "learning": "Cloud storage and deployment"
        },
        {
            "title": "Containerised Web Application",
            "description": (
                "Package a simple web application into a "
                "container and deploy it in a cloud environment."
            ),
            "technologies": "Docker, Linux, AWS",
            "learning": "Containerisation and cloud infrastructure"
        }
    ]
}


# =====================================================
# 5. RESUME TEXT EXTRACTION
# =====================================================

def extract_resume_text(uploaded_file):

    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):

        pdf = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        text = ""

        for page in pdf:
            text += page.get_text() + "\n"

        pdf.close()

        return text

    elif filename.endswith(".docx"):

        document = Document(
            BytesIO(uploaded_file.getvalue())
        )

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + "\n"

        return text

    elif filename.endswith(".txt"):

        return uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        )

    return ""


# =====================================================
# 6. SKILL EXTRACTION
# =====================================================

def extract_skills(text):

    found_skills = []
    text_lower = text.lower()

    for skill, aliases in SKILL_ALIASES.items():

        for alias in aliases:

            pattern = (
                r"(?<!\w)"
                + re.escape(alias.lower())
                + r"(?!\w)"
            )

            if re.search(pattern, text_lower):
                found_skills.append(skill)
                break

    return found_skills


# =====================================================
# 7. LOAD NLP MODEL
# =====================================================

@st.cache_resource
def load_model():

    return SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )


# =====================================================
# 8. SEMANTIC SKILL MATCHING
# =====================================================

def semantic_skill_matching(
    resume_skills,
    required_skills,
    model,
    threshold=0.78
):

    matched = []
    missing = []
    details = []

    if not required_skills:
        return [], [], [], 0

    if not resume_skills:
        return [], required_skills, [], 0

    resume_embeddings = model.encode(
        resume_skills,
        convert_to_tensor=True
    )

    job_embeddings = model.encode(
        required_skills,
        convert_to_tensor=True
    )

    similarity_matrix = util.cos_sim(
        job_embeddings,
        resume_embeddings
    )

    for i, required_skill in enumerate(required_skills):

        best_index = int(
            similarity_matrix[i].argmax().item()
        )

        best_score = float(
            similarity_matrix[i][best_index].item()
        )

        best_resume_skill = resume_skills[best_index]

        if required_skill.lower() == best_resume_skill.lower():
            best_score = 1.0

        if best_score >= threshold:

            matched.append(required_skill)

            details.append({
                "Required Skill": required_skill,
                "Matched Resume Skill": best_resume_skill,
                "Similarity": round(best_score * 100, 2)
            })

        else:
            missing.append(required_skill)

    match_percentage = (
        len(matched) / len(required_skills)
    ) * 100

    return matched, missing, details, match_percentage


# =====================================================
# 9. JOB ROLE RECOMMENDATIONS
# =====================================================

def recommend_job_roles(resume_skills):

    recommendations = []

    for role, required_skills in JOB_ROLES.items():

        matched = [
            skill for skill in required_skills
            if skill in resume_skills
        ]

        missing = [
            skill for skill in required_skills
            if skill not in resume_skills
        ]

        score = (
            len(matched) / len(required_skills)
        ) * 100

        recommendations.append({
            "Job Role": role,
            "Match Percentage": round(score, 2),
            "Matched Skills": matched,
            "Missing Skills": missing
        })

    recommendations.sort(
        key=lambda item: item["Match Percentage"],
        reverse=True
    )

    return recommendations


# =====================================================
# 10. RESUME SECTION EXTRACTION
# =====================================================

SECTION_HEADINGS = (
    r"^\s*(?:projects|academic projects|personal projects|"
    r"project experience|experience|work experience|internship|"
    r"professional experience|education|academic background|"
    r"academic qualifications|skills|technical skills|"
    r"certifications|achievements|leadership|"
    r"leadership & experience)\s*:?\s*$"
)


def get_section(text, heading_pattern, next_heading_pattern):

    heading = re.search(
        heading_pattern,
        text,
        re.IGNORECASE | re.MULTILINE
    )

    if not heading:
        return ""

    section_text = text[heading.end():]

    next_heading = re.search(
        next_heading_pattern,
        section_text,
        re.IGNORECASE | re.MULTILINE
    )

    if next_heading:
        section_text = section_text[:next_heading.start()]

    return section_text.strip()


# =====================================================
# 11. RESUME QUALITY SCORING
# =====================================================

def calculate_resume_score(text, skills):

    skill_score = min(
        (len(set(skills)) / 10) * 30,
        30
    )

    project_text = get_section(
        text,
        r"^\s*(?:projects|academic projects|personal projects|project experience)\s*:?\s*$",
        r"^\s*(?:experience|work experience|education|skills|certifications|achievements|leadership)\s*:?\s*$"
    )

    project_score = 0

    if project_text:

        project_score += 5

        entries = re.findall(
            r"(?m)^\s*(?:[-•*]\s*)?\S.{2,100}$",
            project_text
        )

        project_score += min(len(entries) * 2, 10)

        if re.search(
            r"\b(developed|built|designed|implemented|created|automated|analyzed|engineered)\b",
            project_text,
            re.I
        ):
            project_score += 5

        if any(
            skill.lower() in project_text.lower()
            for skill in skills
        ):
            project_score += 5

        if re.search(
            r"\b(improved|increased|reduced|accuracy|performance|users|percent|%)\b",
            project_text,
            re.I
        ):
            project_score += 5

    project_score = min(project_score, 30)

    experience_text = get_section(
        text,
        r"^\s*(?:experience|work experience|internship|professional experience|leadership & experience)\s*:?\s*$",
        r"^\s*(?:projects|education|skills|certifications|achievements)\s*:?\s*$"
    )

    experience_score = 0

    if experience_text:

        experience_score += 5

        if re.search(
            r"\b(managed|developed|coordinated|implemented|designed|worked|led|assisted|created|organized)\b",
            experience_text,
            re.I
        ):
            experience_score += 5

        if re.search(
            r"\b(20\d{2}|intern|present|months|years)\b",
            experience_text,
            re.I
        ):
            experience_score += 5

        if re.search(
            r"\b(improved|increased|reduced|achieved|delivered|performance|%)\b",
            experience_text,
            re.I
        ):
            experience_score += 5

    experience_score = min(experience_score, 20)

    education_text = get_section(
        text,
        r"^\s*(?:education|academic background|academic qualifications)\s*:?\s*$",
        r"^\s*(?:projects|experience|skills|certifications|achievements)\s*:?\s*$"
    )

    education_score = 0

    if education_text:

        education_score += 5

        if re.search(
            r"\b(B\.?Tech|B\.?E\.?|Bachelor|Master|M\.?Tech|BSc|MSc|degree|diploma)\b",
            education_text,
            re.I
        ):
            education_score += 5

        if re.search(
            r"\b(university|college|institute)\b",
            education_text,
            re.I
        ):
            education_score += 5

        if re.search(
            r"\b20\d{2}\b",
            education_text
        ):
            education_score += 5

    education_score = min(education_score, 20)

    total_score = (
        skill_score
        + project_score
        + experience_score
        + education_score
    )

    breakdown = {
        "Technical Skills": round(skill_score, 2),
        "Projects": round(project_score, 2),
        "Experience": round(experience_score, 2),
        "Education": round(education_score, 2)
    }

    return round(total_score, 2), breakdown


# =====================================================
# 12. PRIORITY-BASED IMPROVEMENT ENGINE
# =====================================================

def add_suggestion(suggestions, priority, title, description, action):

    suggestions.append({
        "priority": priority,
        "title": title,
        "description": description,
        "action": action
    })


def generate_resume_suggestions(
    text,
    resume_skills,
    required_skills,
    missing_skills,
    breakdown
):

    suggestions = {
        "Technical Skills": [],
        "Projects": [],
        "Experience": [],
        "Education": []
    }

    # -----------------------------------------------
    # TECHNICAL SKILLS
    # -----------------------------------------------

    if missing_skills:

        high_priority = missing_skills[:5]

        add_suggestion(
            suggestions["Technical Skills"],
            "High",
            "Develop the most relevant missing skills",
            "These job-description skills were not detected: "
            + ", ".join(high_priority),
            "Learn the skills you genuinely need and demonstrate "
            "them through a practical project or coursework."
        )

        if len(missing_skills) > 5:

            add_suggestion(
                suggestions["Technical Skills"],
                "Medium",
                "Review additional job requirements",
                "Other undetected skills: "
                + ", ".join(missing_skills[5:]),
                "Prioritise the skills most relevant to your "
                "target role rather than adding every keyword."
            )

    else:

        add_suggestion(
            suggestions["Technical Skills"],
            "Low",
            "Demonstrate your recognised skills",
            "All recognised skills from the job description "
            "were detected.",
            "Make sure your projects and experience explain "
            "how you actually used these skills."
        )

    if len(resume_skills) < 8:

        add_suggestion(
            suggestions["Technical Skills"],
            "Medium",
            "Expand your technical skills section",
            "The system detected fewer than eight recognised skills.",
            "Include relevant languages, frameworks, databases "
            "and tools that you can genuinely use."
        )

    # -----------------------------------------------
    # PROJECTS
    # -----------------------------------------------

    project_text = get_section(
        text,
        r"^\s*(?:projects|academic projects|personal projects|project experience)\s*:?\s*$",
        r"^\s*(?:experience|work experience|education|skills|certifications|achievements|leadership)\s*:?\s*$"
    )

    if not project_text:

        add_suggestion(
            suggestions["Projects"],
            "High",
            "Add a Projects section",
            "No recognisable Projects heading was found.",
            "Add two or three relevant academic or personal "
            "projects. Include your contribution and technologies."
        )

    else:

        action_pattern = (
            r"\b(developed|built|designed|implemented|created|"
            r"automated|analyzed|analysed|engineered)\b"
        )

        if not re.search(action_pattern, project_text, re.I):

            add_suggestion(
                suggestions["Projects"],
                "Medium",
                "Use stronger action verbs",
                "Your project section does not contain common "
                "development action verbs.",
                "Start bullets with words such as Developed, "
                "Implemented, Designed or Automated."
            )

        if not re.search(
            r"\b(using|with|technologies|tools|frameworks)\b",
            project_text,
            re.I
        ):

            add_suggestion(
                suggestions["Projects"],
                "Medium",
                "Mention project technologies",
                "The project descriptions may not clearly explain "
                "which technologies were used.",
                "Mention the actual programming languages, "
                "frameworks, libraries and databases."
            )

        if not re.search(
            r"\b(improved|increased|reduced|accuracy|performance|"
            r"users|percent|%|achieved|result)\b",
            project_text,
            re.I
        ):

            add_suggestion(
                suggestions["Projects"],
                "Medium",
                "Explain project outcomes",
                "Measurable results or specific outcomes were "
                "not detected.",
                "Add a genuine result, such as a measured "
                "accuracy, feature completed or processing "
                "improvement. Do not invent figures."
            )

    # -----------------------------------------------
    # EXPERIENCE
    # -----------------------------------------------

    experience_text = get_section(
        text,
        r"^\s*(?:experience|work experience|internship|professional experience|leadership & experience)\s*:?\s*$",
        r"^\s*(?:projects|education|skills|certifications|achievements)\s*:?\s*$"
    )

    if not experience_text:

        add_suggestion(
            suggestions["Experience"],
            "Medium",
            "Show relevant practical experience",
            "No recognisable Experience section was found.",
            "If you have no formal work experience, include "
            "academic responsibilities, technical club work, "
            "volunteering, competitions or leadership."
        )

    else:

        if not re.search(
            r"\b(managed|developed|coordinated|implemented|"
            r"designed|worked|led|assisted|created|organized|"
            r"analysed|analyzed)\b",
            experience_text,
            re.I
        ):

            add_suggestion(
                suggestions["Experience"],
                "Medium",
                "Describe your responsibilities",
                "Specific responsibility-related action verbs "
                "were not detected.",
                "Explain what you personally contributed, "
                "rather than only listing a position."
            )

        if not re.search(
            r"\b(20\d{2}|intern|present|months|years)\b",
            experience_text,
            re.I
        ):

            add_suggestion(
                suggestions["Experience"],
                "Low",
                "Clarify experience dates",
                "Dates or duration information were not detected.",
                "Add accurate start dates, end dates and "
                "role duration."
            )

    # -----------------------------------------------
    # EDUCATION
    # -----------------------------------------------

    education_text = get_section(
        text,
        r"^\s*(?:education|academic background|academic qualifications)\s*:?\s*$",
        r"^\s*(?:projects|experience|skills|certifications|achievements)\s*:?\s*$"
    )

    if not education_text:

        add_suggestion(
            suggestions["Education"],
            "High",
            "Add an Education section",
            "No recognisable Education heading was found.",
            "Include your degree, university, branch and "
            "expected graduation year."
        )

    else:

        if not re.search(
            r"\b(B\.?Tech|B\.?E\.?|Bachelor|Master|M\.?Tech|"
            r"BSc|MSc|degree|diploma)\b",
            education_text,
            re.I
        ):

            add_suggestion(
                suggestions["Education"],
                "Medium",
                "Mention your degree",
                "A degree or qualification was not detected.",
                "Clearly state your qualification and field of study."
            )

        if not re.search(
            r"\b(university|college|institute)\b",
            education_text,
            re.I
        ):

            add_suggestion(
                suggestions["Education"],
                "Medium",
                "Mention your institution",
                "A university or college name was not detected.",
                "Include the official name of your educational institution."
            )

        if not re.search(r"\b20\d{2}\b", education_text):

            add_suggestion(
                suggestions["Education"],
                "Low",
                "Add academic dates",
                "A graduation year or academic date was not detected.",
                "Include your expected graduation year."
            )

    # Add a positive observation when a category has no issues.

    for category in suggestions:

        if not suggestions[category]:

            add_suggestion(
                suggestions[category],
                "Low",
                "Maintain this section",
                "The current automated checks did not identify "
                "a specific issue.",
                "Continue keeping this information accurate "
                "and relevant to the position."
            )

    return suggestions


# =====================================================
# 13. BEFORE-AND-AFTER BULLET IMPROVEMENTS
# =====================================================

def generate_bullet_improvements(text):

    lines = [
        line.strip(" •-* \t")
        for line in text.splitlines()
        if len(line.strip()) >= 25
    ]

    action_words = (
        "developed", "built", "created", "designed",
        "implemented", "managed", "analysed",
        "analyzed", "worked", "assisted",
        "automated", "led"
    )

    candidates = []

    for line in lines:

        lower = line.lower()

        if any(word in lower for word in action_words):
            candidates.append(line)

    improvements = []

    for original in candidates[:5]:

        improved = original

        replacements = [
            (r"\bworked on\b", "Contributed to"),
            (r"\bhelped with\b", "Supported"),
            (r"\bmade\b", "Developed"),
            (r"\bdid\b", "Executed"),
            (r"\bused\b", "Applied")
        ]

        for pattern, replacement in replacements:

            improved = re.sub(
                pattern,
                replacement,
                improved,
                flags=re.IGNORECASE
            )

        if improved == original:

            improved = (
                original.rstrip(".")
                + ", highlighting the implementation, "
                "technologies and contribution."
            )

        else:

            improved = (
                improved.rstrip(".")
                + ". Add the specific technologies and "
                "outcome if they are not already included."
            )

        improvements.append({
            "before": original,
            "after": improved
        })

    return improvements


# =====================================================
# 14. ROLE-BASED PROJECT RECOMMENDATIONS
# =====================================================

def recommend_projects(target_role, missing_skills):

    ideas = PROJECT_IDEAS.get(target_role, [])

    results = []

    for idea in ideas:

        results.append({
            "title": idea["title"],
            "description": idea["description"],
            "technologies": idea["technologies"],
            "learning": idea["learning"]
        })

    if missing_skills:

        extra = {
            "title": "Build a Skill Demonstration Project",
            "description": (
                "Create a small practical application that "
                "demonstrates selected skills from the job requirements."
            ),
            "technologies": ", ".join(missing_skills[:4]),
            "learning": (
                "Demonstrate your understanding through "
                "implementation, documentation and testing."
            )
        }

        results.append(extra)

    return results


# =====================================================
# 15. RESUME BULLET EXAMPLE GENERATOR
# =====================================================

def generate_example_bullets(target_role):

    examples = {
        "Data Scientist": [
            "Developed a data analysis pipeline using Python and Pandas "
            "to clean and transform structured datasets.",
            "Implemented and evaluated machine learning models using "
            "Scikit-learn to compare predictive performance."
        ],

        "Data Analyst": [
            "Analysed structured datasets using SQL and Python to "
            "identify patterns and trends.",
            "Created an interactive dashboard using Power BI to "
            "communicate key business metrics."
        ],

        "Machine Learning Engineer": [
            "Implemented a machine learning pipeline using Python "
            "and Scikit-learn for model training and evaluation.",
            "Performed feature preprocessing and model comparison "
            "to assess predictive performance."
        ],

        "AI Engineer": [
            "Developed an NLP application to process and analyse "
            "textual information.",
            "Implemented a text classification workflow using "
            "Python and machine learning libraries."
        ],

        "Software Engineer": [
            "Developed application functionality using Python "
            "and modular programming principles.",
            "Implemented data structures and algorithms to "
            "organise and process application data."
        ],

        "Frontend Developer": [
            "Developed responsive user interface components using "
            "HTML, CSS and JavaScript.",
            "Implemented reusable React components to improve "
            "interface organisation."
        ],

        "Backend Developer": [
            "Developed REST API endpoints using Python and FastAPI "
            "to manage application data.",
            "Implemented database operations to create, retrieve, "
            "update and delete records."
        ],

        "Cloud Engineer": [
            "Configured cloud resources for application deployment "
            "and storage.",
            "Containerised an application using Docker and documented "
            "the deployment workflow."
        ]
    }

    return examples.get(target_role, [])


# =====================================================
# 16. EVALUATION ENGINE
# =====================================================

def evaluate_skill_extraction(test_data):

    y_true = []
    y_pred = []

    total_time = 0
    results = []

    all_skills = set(SKILL_ALIASES.keys())

    for index, row in test_data.iterrows():

        resume_text = str(row["resume_text"])

        expected_skills = [
            skill.strip()
            for skill in str(row["expected_skills"]).split(",")
            if skill.strip()
        ]

        expected_set = set(expected_skills)

        unknown_skills = expected_set - all_skills

        if unknown_skills:

            raise ValueError(
                "Unknown expected skill labels: "
                + ", ".join(sorted(unknown_skills))
            )

        start_time = time.perf_counter()

        predicted_skills = extract_skills(resume_text)

        processing_time = time.perf_counter() - start_time

        total_time += processing_time

        predicted_set = set(predicted_skills)

        for skill in all_skills:

            y_true.append(
                1 if skill in expected_set else 0
            )

            y_pred.append(
                1 if skill in predicted_set else 0
            )

        results.append({
            "Resume": index + 1,
            "Expected Skills": ", ".join(sorted(expected_set)),
            "Detected Skills": ", ".join(sorted(predicted_set)),
            "Correctly Detected": ", ".join(
                sorted(expected_set & predicted_set)
            ),
            "Missed Skills": ", ".join(
                sorted(expected_set - predicted_set)
            ),
            "Incorrect Detection": ", ".join(
                sorted(predicted_set - expected_set)
            ),
            "Processing Time (seconds)": round(
                processing_time, 4
            )
        })

    precision = precision_score(
        y_true, y_pred, zero_division=0
    )

    recall = recall_score(
        y_true, y_pred, zero_division=0
    )

    f1 = f1_score(
        y_true, y_pred, zero_division=0
    )

    metrics = {
        "Precision": round(precision * 100, 2),
        "Recall": round(recall * 100, 2),
        "F1-score": round(f1 * 100, 2),
        "Average Processing Time": round(
            total_time / len(test_data), 4
        )
    }

    return metrics, results


# =====================================================
# 17. RESUME ANALYSIS INTERFACE
# =====================================================

st.header("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf", "docx", "txt"]
)

st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Enter job requirements..."
)


# =====================================================
# 18. ANALYZE RESUME
# =====================================================

if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:

        st.warning("Please upload your resume.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            resume_text = extract_resume_text(uploaded_file)

            if not resume_text.strip():

                st.error("No readable text found in the resume.")
                st.stop()

            st.success("Resume text extracted successfully!")

            st.header("3. Extracted Resume Content")

            st.text_area(
                "Resume Text",
                value=resume_text,
                height=250
            )

            resume_skills = extract_skills(resume_text)
            required_skills = extract_skills(job_description)

            st.header("4. Skills Identified")

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Resume Skills")
                st.write(resume_skills)

            with col2:
                st.subheader("Required Job Skills")
                st.write(required_skills)

            matched = []
            missing = []
            details = []
            job_score = 0

            if required_skills:

                with st.spinner("Loading NLP model..."):

                    model = load_model()

                    matched, missing, details, job_score = (
                        semantic_skill_matching(
                            resume_skills,
                            required_skills,
                            model
                        )
                    )

                st.header("5. Skill Gap Analysis")

                col3, col4 = st.columns(2)

                with col3:

                    st.subheader("Matched Skills")

                    if matched:
                        st.success(", ".join(matched))
                    else:
                        st.info("No matching skills found.")

                with col4:

                    st.subheader("Missing Skills")

                    if missing:
                        st.warning(", ".join(missing))
                    else:
                        st.success("All detected skills matched!")

                if details:

                    st.subheader("Semantic Matching Details")

                    st.dataframe(
                        pd.DataFrame(details),
                        use_container_width=True
                    )

                st.header("6. Job Compatibility Score")

                st.metric(
                    "Skill Match Percentage",
                    f"{job_score:.2f}%"
                )

                st.progress(int(job_score))

                st.caption(
                    "This is detected skill coverage, not "
                    "the probability of getting hired."
                )

            else:

                st.warning(
                    "No recognised skills were found in the job description."
                )

            # Job role recommendations

            st.header("7. Recommended Job Roles")

            recommendations = recommend_job_roles(resume_skills)

            if resume_skills:

                for index, item in enumerate(
                    recommendations[:5], start=1
                ):

                    with st.expander(
                        f"{index}. {item['Job Role']} — "
                        f"{item['Match Percentage']}%"
                    ):

                        st.write("**Matched Skills**")
                        st.write(item["Matched Skills"])

                        st.write("**Skills to Develop**")
                        st.write(item["Missing Skills"])

            else:

                st.warning("No skills detected for recommendations.")

            # Resume score

            st.divider()

            st.header("8. Resume Quality Score")

            resume_score, breakdown = calculate_resume_score(
                resume_text,
                resume_skills
            )

            st.metric(
                "Resume Quality Indicator",
                f"{resume_score}/100"
            )

            st.progress(int(resume_score))

            st.caption(
                "This is a rule-based prototype score, "
                "not a validated measure of hiring success."
            )

            score_df = pd.DataFrame({
                "Category": list(breakdown.keys()),
                "Points": list(breakdown.values()),
                "Maximum Points": [30, 30, 20, 20]
            })

            st.bar_chart(
                score_df.set_index("Category")["Points"]
            )

            st.dataframe(
                score_df,
                use_container_width=True,
                hide_index=True
            )

            # Improvement engine

            st.divider()

            st.header("9. Personalised Resume Improvement Engine")

            suggestions = generate_resume_suggestions(
                resume_text,
                resume_skills,
                required_skills,
                missing,
                breakdown
            )

            priority_colors = {
                "High": "🔴",
                "Medium": "🟠",
                "Low": "🟢"
            }

            for category, items in suggestions.items():

                with st.expander(
                    category,
                    expanded=True
                ):

                    for item in items:

                        st.markdown(
                            f"### {priority_colors[item['priority']]} "
                            f"{item['title']}"
                        )

                        st.caption(
                            f"Priority: {item['priority']}"
                        )

                        st.write(item["description"])

                        st.write(
                            "**What you should do:** "
                            + item["action"]
                        )

                        st.divider()

            # Before and after bullets

            st.header("10. Before-and-After Resume Examples")

            bullet_improvements = generate_bullet_improvements(
                resume_text
            )

            if bullet_improvements:

                for index, item in enumerate(
                    bullet_improvements, start=1
                ):

                    with st.expander(
                        f"Resume bullet example {index}"
                    ):

                        st.write("**Original text**")
                        st.write(item["before"])

                        st.write("**Suggested draft**")
                        st.success(item["after"])

                        st.caption(
                            "Review this draft and only retain "
                            "details that accurately describe your work."
                        )

            else:

                st.info(
                    "No suitable experience or project bullet points "
                    "were detected for rewriting. Add descriptive "
                    "project bullets to receive examples."
                )

            # Role-based projects

            st.header("11. Recommended Projects for Your Career Goal")

            role_options = list(JOB_ROLES.keys())

            default_role = (
                "Data Scientist"
                if "Data Scientist" in role_options
                else role_options[0]
            )

            selected_role = st.selectbox(
                "Choose your target job role",
                role_options,
                index=role_options.index(default_role)
            )

            project_recommendations = recommend_projects(
                selected_role,
                missing
            )

            for project in project_recommendations:

                with st.expander(project["title"]):

                    st.write(project["description"])

                    st.write(
                        "**Suggested technologies:** "
                        + project["technologies"]
                    )

                    st.write(
                        "**What you will learn:** "
                        + project["learning"]
                    )

            # Bullet examples

            st.header("12. Example Resume Bullet Points")

            st.caption(
                "These are illustrative examples. Use them only "
                "if they accurately describe work you have completed."
            )

            examples = generate_example_bullets(selected_role)

            for example in examples:

                st.write("• " + example)

            st.success(
                "Resume analysis completed successfully!"
            )

        except Exception as error:

            st.error(f"An error occurred: {error}")


# =====================================================
# 19. EVALUATION DASHBOARD
# =====================================================

st.divider()

st.header("13. ResumeIQ Evaluation Dashboard")

st.write(
    "Evaluate the skill extraction system using "
    "a manually labelled resume dataset."
)

st.info(
    "Upload a CSV with resume_text and expected_skills columns. "
    "Expected skills must be manually verified."
)

template = pd.DataFrame({
    "resume_text": [
        "Developed a project using Python, SQL and Pandas."
    ],
    "expected_skills": [
        "Python, SQL, Pandas"
    ]
})

st.download_button(
    label="Download Evaluation CSV Template",
    data=template.to_csv(index=False),
    file_name="resumeiq_evaluation_template.csv",
    mime="text/csv"
)

evaluation_file = st.file_uploader(
    "Upload labelled evaluation dataset",
    type=["csv"],
    key="evaluation_upload"
)

if evaluation_file is not None:

    try:

        test_data = pd.read_csv(evaluation_file)

        required_columns = {
            "resume_text",
            "expected_skills"
        }

        if not required_columns.issubset(test_data.columns):

            st.error(
                "CSV must contain resume_text and expected_skills columns."
            )

        elif test_data.empty:

            st.warning("Your evaluation dataset is empty.")

        elif test_data[
            ["resume_text", "expected_skills"]
        ].isnull().any().any():

            st.error("Please fill in all dataset values.")

        else:

            if st.button("Evaluate ResumeIQ", type="primary"):

                metrics, results = evaluate_skill_extraction(
                    test_data
                )

                st.subheader("Evaluation Results")

                col1, col2 = st.columns(2)
                col3, col4 = st.columns(2)

                col1.metric(
                    "Precision",
                    f"{metrics['Precision']}%"
                )

                col2.metric(
                    "Recall",
                    f"{metrics['Recall']}%"
                )

                col3.metric(
                    "F1-score",
                    f"{metrics['F1-score']}%"
                )

                col4.metric(
                    "Average Processing Time",
                    f"{metrics['Average Processing Time']} sec"
                )

                metric_df = pd.DataFrame({
                    "Metric": [
                        "Precision", "Recall", "F1-score"
                    ],
                    "Score": [
                        metrics["Precision"],
                        metrics["Recall"],
                        metrics["F1-score"]
                    ]
                })

                st.subheader("Metrics Visualization")

                st.bar_chart(
                    metric_df.set_index("Metric")
                )

                results_df = pd.DataFrame(results)

                st.subheader("Resume-wise Evaluation")

                st.dataframe(
                    results_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.download_button(
                    "Download Evaluation Results",
                    data=results_df.to_csv(index=False),
                    file_name="resumeiq_evaluation_results.csv",
                    mime="text/csv"
                )

                st.success("Evaluation completed successfully!")

    except Exception as error:

        st.error(f"Evaluation error: {error}")
