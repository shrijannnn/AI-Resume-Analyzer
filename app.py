from flask import Flask, render_template, request
from analyzer import extract_text, analyze_resume
import os

app = Flask(__name__)
from database import init_db, save_analysis
init_db()

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["resume"]

    jd = request.form["job_description"]

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    resume_text = extract_text(filepath)

    score, missing_skills, suggestions = analyze_resume(
        resume_text,
        jd
    )

    save_analysis(
        file.filename,
        score,
        missing_skills
    )

    return render_template(
        "result.html",
        score=score,
        missing_skills=missing_skills,
        suggestions=suggestions
    )


if __name__ == "__main__":
    app.run(debug=True)