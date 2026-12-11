# 🚀 AI-Powered Resume Scorer

An AI-powered web application that analyzes resumes against job descriptions and provides intelligent feedback through resume scoring, skill extraction, and job compatibility analysis.

Built using Python, Flask, Machine Learning, Natural Language Processing (NLP), and a responsive web interface.

## 📌 Project Overview

The **AI-Powered Resume Scorer** helps candidates understand how well their resumes match specific job requirements.

Users can upload their resumes and enter a job description. The application analyzes the resume, identifies relevant skills, compares them with required job skills, and generates a resume score with detailed feedback.

## ✨ Key Features

- 📄 **Resume Upload:** Upload resumes in PDF and TXT formats.
- 📝 **Job Description Input:** Enter the target job description for analysis.
- 📊 **Resume Scoring:** Generate a resume score out of 10.
- 🧠 **Candidate Skill Extraction:** Identify skills mentioned in the uploaded resume.
- 🎯 **Required Skills Identification:** Extract important skills from the job description.
- ⚠️ **Missing Skills Detection:** Identify skills required by the job but missing from the resume.
- 💼 **Job Compatibility Analysis:** Evaluate how well the candidate's skills match the job requirements.
- 👤 **Candidate Information:** Display the candidate's name in the analysis results.
- 🌌 **Interactive UI:** Dark-themed interface with animated visual effects.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF and text processing |
| Frontend | HTML, CSS, JavaScript |
| PDF Processing | PyPDF2 |
| Data Processing | NumPy, Pandas |
| Model Storage | Joblib / Pickle |
| Containerization | Docker |

## ⚙️ How the Application Works

1. The user uploads a resume.
2. The user enters a job description.
3. The application extracts text from the resume.
4. Resume content is analyzed to identify candidate skills.
5. Job description content is analyzed to identify required skills.
6. Candidate skills are compared with job requirements.
7. Missing skills are identified.
8. The application generates a resume score and job compatibility result.
9. Results are displayed through the web interface.

## 🏗️ Project Structure

```text
AI-Resume-Scorer/
│
├── app.py
├── model.pkl
├── tfidf.pkl
├── requirements.txt
├── Dockerfile
├── .dockerignore
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md
```

## 💻 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/LahariKotturi/AI-Resume-Scorer.git
cd AI-Resume-Scorer
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

### 3. Activate the Environment

For Windows PowerShell:

```bash
myenv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Browser

```text
http://127.0.0.1:5000
```

## 🖥️ Application Preview

![AI-Powered Resume Scorer UI](./static/resume-scorer-ui.png)

## 📊 Resume Analysis Results

![Resume Analysis Results](./static/resume-scorer-results.png)

## 📊 Application Results

The application provides:

- Resume score out of 10.
- Candidate skills.
- Required job skills.
- Missing skills.
- Job compatibility analysis.

## 🎯 Project Objectives

- Automate resume evaluation.
- Improve understanding of job requirements.
- Help candidates identify missing technical skills.
- Provide insights into resume and job compatibility.
- Demonstrate the practical application of AI, ML, and NLP.

## 🔮 Future Enhancements

- Support for DOCX resume uploads.
- Advanced semantic matching using transformer models.
- Personalized recommendations for missing skills.
- Resume improvement suggestions.
- Recruiter dashboard.
- Cloud deployment.

## 👩‍💻 Author

**Lahari Kotturi**

Data Science Undergraduate | AI & ML Enthusiast

GitHub: [LahariKotturi](https://github.com/LahariKotturi)

## 📚 Technologies and Documentation

- [Python](https://www.python.org/)
- [Flask](https://flask.palletsprojects.com/)
- [Scikit-learn](https://scikit-learn.org/)
- [PyPDF2](https://pypdf2.readthedocs.io/)
- [Docker](https://docs.docker.com/)

---

