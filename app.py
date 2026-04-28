from flask import Flask, render_template, request
import os

from utils.parser import extract_text
from utils.cleaner import clean_text
from utils.skills import extract_skills, extract_entities
from utils.matcher import match_score, missing_skills

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Ensure uploads folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["resume"]
        job_desc = request.form["job_desc"]

        # Save uploaded file
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        # Process resume
        text = extract_text(filepath)
        clean = clean_text(text)

        skills_resume = extract_skills(clean)
        entities = extract_entities(clean)

        # Process job description
        job_clean = clean_text(job_desc)
        skills_job = extract_skills(job_clean)

        # Matching
        score = match_score(clean, job_desc)
        matched, missing = missing_skills(skills_resume, skills_job)

        # Suggestions (NEW 🔥)
        suggestions = [f"Learn {skill}" for skill in missing]

        return render_template("index.html",
                               skills=skills_resume,
                               score=score,
                               entities=entities,
                               matched=matched,
                               missing=missing,
                               suggestions=suggestions)

    # Initial load (no data)
    return render_template("index.html",
                           skills=None,
                           score=None,
                           entities=None,
                           matched=None,
                           missing=None,
                           suggestions=None)

if __name__ == "__main__":
    app.run(debug=True)