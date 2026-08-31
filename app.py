from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    send_from_directory
)

from pathlib import Path
from datetime import datetime
import json
import os
import uuid


# =========================================================
# APP CONFIGURATION
# =========================================================

app = Flask(__name__)
app.secret_key = "abdul_sami_portfolio_secret_key_2026"


BASE_DIR = Path(__file__).resolve().parent
DATABASE_FILE = BASE_DIR / "database.json"

CV_FOLDER = BASE_DIR / "static" / "files"
CV_FILE = "Updated_CV.pdf"


# =========================================================
# DEFAULT DATABASE
# =========================================================

DEFAULT_DATABASE = {

    "projects": [

        {
            "id": "zabprob",
            "title": "ZabProb",
            "subtitle": "Automated Probation Management System",
            "category": "AI / Academic System",
            "filter": "ai",
            "icon": "fa-solid fa-graduation-cap",
            "description": "Final Year Project developed to digitise and organize academic probation management workflows for universities.",
            "technologies": [
                "Python",
                "Flask",
                "HTML",
                "CSS",
                "JavaScript"
            ],
            "featured": True
        },

        {
            "id": "steel-core-gym",
            "title": "Steel Core Gym",
            "subtitle": "Gym SaaS Management System",
            "category": "SaaS Platform",
            "filter": "saas",
            "icon": "fa-solid fa-dumbbell",
            "description": "A complete Gym SaaS platform featuring multi-gym architecture, member management, attendance, payments, subscription plans, analytics and Excel reports.",
            "technologies": [
                "Python",
                "Flask",
                "Firebase",
                "JavaScript",
                "OpenPyXL"
            ],
            "featured": True
        },

        {
            "id": "prime-code",
            "title": "Prime Code Solutions",
            "subtitle": "Employee Management System",
            "category": "Business Application",
            "filter": "business",
            "icon": "fa-solid fa-users-gear",
            "description": "Employee management application with Admin and Employee dashboards, attendance, task management, leave requests, notifications, salaries and performance reports.",
            "technologies": [
                "Python",
                "Flask",
                "Firebase",
                "HTML",
                "CSS",
                "JavaScript"
            ],
            "featured": True
        },

        {
            "id": "code-nova",
            "title": "Code Nova",
            "subtitle": "Full Stack Web Application",
            "category": "Full Stack",
            "filter": "fullstack",
            "icon": "fa-solid fa-code",
            "description": "A responsive full-stack web project developed with Flask, Python and modern frontend technologies.",
            "technologies": [
                "Python",
                "Flask",
                "HTML",
                "CSS",
                "JavaScript"
            ],
            "featured": True
        },

        {
            "id": "hf-electronics",
            "title": "HF Electronics",
            "subtitle": "Business Web Platform",
            "category": "Full Stack",
            "filter": "fullstack",
            "icon": "fa-solid fa-microchip",
            "description": "A Flask-based responsive business website developed with frontend and backend functionality.",
            "technologies": [
                "Python",
                "Flask",
                "HTML",
                "CSS",
                "JavaScript"
            ],
            "featured": True
        },

        {
            "id": "nexgen",
            "title": "NexGen Solutions",
            "subtitle": "Modern Web Solution",
            "category": "Full Stack",
            "filter": "fullstack",
            "icon": "fa-solid fa-laptop-code",
            "description": "A modern full-stack Flask project focused on responsive interfaces and backend integration.",
            "technologies": [
                "Python",
                "Flask",
                "HTML",
                "CSS",
                "JavaScript"
            ],
            "featured": True
        },

        {
            "id": "devnova",
            "title": "DevNova",
            "subtitle": "Developer Web Platform",
            "category": "Full Stack",
            "filter": "fullstack",
            "icon": "fa-solid fa-terminal",
            "description": "A professional Flask-powered web project designed using modern frontend and backend development techniques.",
            "technologies": [
                "Python",
                "Flask",
                "HTML",
                "CSS",
                "JavaScript"
            ],
            "featured": True
        },

        {
            "id": "pizzapoint",
            "title": "PizzaPoint",
            "subtitle": "Restaurant Web Application",
            "category": "Business Website",
            "filter": "business",
            "icon": "fa-solid fa-pizza-slice",
            "description": "A modern restaurant website featuring menu presentation, special deals, interactive sections, quick ordering and responsive UI.",
            "technologies": [
                "Python",
                "Flask",
                "HTML",
                "CSS",
                "JavaScript"
            ],
            "featured": True
        }

    ],

    "messages": []
}


# =========================================================
# DATABASE FUNCTIONS
# =========================================================

def ensure_database():

    if not DATABASE_FILE.exists():

        with open(DATABASE_FILE, "w", encoding="utf-8") as file:

            json.dump(
                DEFAULT_DATABASE,
                file,
                indent=4,
                ensure_ascii=False
            )


def load_database():

    ensure_database()

    try:

        with open(DATABASE_FILE, "r", encoding="utf-8") as file:

            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):

        return DEFAULT_DATABASE.copy()


def save_database(data):

    temporary_file = DATABASE_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    os.replace(
        temporary_file,
        DATABASE_FILE
    )


# =========================================================
# HOME
# =========================================================

@app.route("/")
def home():

    database = load_database()

    projects = database.get("projects", [])

    return render_template(
        "index.html",
        projects=projects
    )


# =========================================================
# CONTACT FORM
# =========================================================

@app.route("/contact", methods=["POST"])
def submit_contact():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not subject or not message:

        flash(
            "Please complete all required fields.",
            "error"
        )

        return redirect(
            url_for("home") + "#contact"
        )

    database = load_database()

    messages = database.get("messages", [])

    messages.append({

        "id": str(uuid.uuid4()),

        "name": name,

        "email": email,

        "subject": subject,

        "message": message,

        "status": "unread",

        "created_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    })

    database["messages"] = messages

    save_database(database)

    flash(
        "Thank you! Your message has been sent successfully.",
        "success"
    )

    return redirect(
        url_for("home") + "#contact"
    )


# =========================================================
# DOWNLOAD CV
# =========================================================

@app.route("/download-cv")
def download_cv():

    cv_path = CV_FOLDER / CV_FILE

    if not cv_path.exists():

        flash(
            "CV file has not been added yet.",
            "error"
        )

        return redirect(
            url_for("home")
        )

    return send_from_directory(
        CV_FOLDER,
        CV_FILE,
        as_attachment=True
    )


# =========================================================
# RUN APP
# =========================================================

if __name__ == "__main__":

    ensure_database()

    app.run(
        debug=True
    )