from flask import Flask, render_template, request
import joblib
import PyPDF2
import re
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
TFIDF_PATH = os.path.join(os.path.dirname(__file__), "tfidf.pkl")

model = joblib.load(MODEL_PATH)
tfidf = joblib.load(TFIDF_PATH)


def extract_text(file):
    """Extract text from PDF or TXT file"""
    if file.filename.endswith(".txt"):
        return file.read().decode("utf-8")
    elif file.filename.endswith(".pdf"):
        reader = PyPDF2.PdfReader(file)
        text = []
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text.append(content)
        return "\n".join(text)
    else:
        return ""


def extract_name(text):
    """Basic name extraction using regex"""
    match = re.search(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b", text)
    return match.group() if match else "Candidate"
    
SKILLS = [
    "Python", "Java", "C++", "SQL", "MySQL",
    "MongoDB", "Excel", "Power BI", "Tableau",
    "Machine Learning", "Deep Learning",
    "Artificial Intelligence", "Data Analysis",
    "Data Visualization", "Statistics",
    "NLP", "Natural Language Processing",
    "Computer Vision", "TensorFlow", "PyTorch",
    "Scikit-learn", "Pandas", "NumPy",
    "Flask", "Django", "HTML", "CSS",
    "JavaScript", "AWS", "Azure", "Docker",
    "Git", "GitHub"
]


def extract_skills(text):
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def calculate_job_match(resume_text, job_description):
    vectorizer = TfidfVectorizer(stop_words="english")

    vectors = vectorizer.fit_transform([
        resume_text,
        job_description
    ])

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)



@app.route("/", methods=["GET", "POST"])
def index():
    name = None
    score = None
    candidate_skills = []
    required_skills = []
    missing_skills = []
    job_match = None

    if request.method == "POST":
        file = request.files.get("resume")
        job_description = request.form.get("job_description", "")

        if file:
            text = extract_text(file)

            if text.strip():
                name = extract_name(text)

                # Existing resume screening score
                vector = tfidf.transform([text])
                score = round(
                    model.predict_proba(vector).max() * 10, 2
                )

                # Extract candidate skills
                candidate_skills = extract_skills(text)

                # Extract required job skills
                required_skills = extract_skills(job_description)

                # Find missing skills
                missing_skills = [
                    skill for skill in required_skills
                    if skill not in candidate_skills
                ]

                # Calculate job compatibility
                if job_description.strip():
                    job_match = calculate_job_match(
                        text, job_description
                    )

    return render_template(
        "index.html",
        name=name,
        score=score,
        candidate_skills=candidate_skills,
        required_skills=required_skills,
        missing_skills=missing_skills,
        job_match=job_match
    )



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
