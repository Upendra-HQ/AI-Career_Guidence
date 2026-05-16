from pathlib import Path
import logging

import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model" / "career_model.pkl"

CAREERS = [
    "Data Scientist",
    "Software Developer",
    "AI/ML Engineer",
    "Business Analyst",
    "Cybersecurity Specialist",
    "Cloud Engineer",
    "Digital Marketing & Content Strategist",
    "UI/UX Designer",
    "Blockchain Developer",
    "Product Manager",
    "Finance Analyst",
    "Data Engineer",
    "Prompt Engineer / AI Trainer",
    "Sustainability / ESG Consultant",
    "Network/System Admin",
]

CAREER_INFO = {
    "Data Scientist": {
        "desc": "Find patterns in data and build predictive models for smarter decisions.",
        "skills": ["Python", "SQL", "Statistics", "Machine Learning", "Data Visualization"],
        "roadmap": ["Strengthen Python and SQL", "Build dashboards and notebooks", "Learn ML model evaluation"],
        "projects": ["Student performance prediction", "Sales forecasting dashboard"],
    },
    "Software Developer": {
        "desc": "Build reliable apps, websites, APIs, and software products.",
        "skills": ["Python", "Java", "JavaScript", "React", "Git", "DSA"],
        "roadmap": ["Practice DSA basics", "Create full-stack projects", "Learn testing and Git workflows"],
        "projects": ["College event portal", "Task manager with login"],
    },
    "AI/ML Engineer": {
        "desc": "Train, tune, and deploy machine learning and deep learning systems.",
        "skills": ["Python", "TensorFlow", "Deep Learning", "Model Deployment", "MLOps"],
        "roadmap": ["Master ML fundamentals", "Train deep learning models", "Deploy a model as an API"],
        "projects": ["Image classifier", "Resume screening model"],
    },
    "Business Analyst": {
        "desc": "Connect business questions with data, dashboards, and practical recommendations.",
        "skills": ["Excel", "SQL", "Power BI", "Communication", "Critical Thinking"],
        "roadmap": ["Learn Excel analysis", "Build Power BI dashboards", "Practice requirement gathering"],
        "projects": ["Retail KPI dashboard", "Customer feedback analysis"],
    },
    "Cybersecurity Specialist": {
        "desc": "Protect systems, networks, and data from security threats.",
        "skills": ["Networking", "Linux", "Cybersecurity", "Risk Analysis", "Security Tools"],
        "roadmap": ["Learn network fundamentals", "Practice Linux security", "Study ethical hacking basics"],
        "projects": ["Password strength checker", "Network vulnerability report"],
    },
    "Cloud Engineer": {
        "desc": "Design, deploy, and maintain scalable cloud infrastructure.",
        "skills": ["Cloud", "AWS", "Docker", "Kubernetes", "Linux", "DevOps"],
        "roadmap": ["Learn one cloud platform", "Containerize applications", "Automate deployments"],
        "projects": ["Deploy Flask app on cloud", "CI/CD pipeline demo"],
    },
    "Digital Marketing & Content Strategist": {
        "desc": "Grow audiences using SEO, content, social media, analytics, and campaigns.",
        "skills": ["SEO", "Content", "Social Media", "Analytics", "Creativity"],
        "roadmap": ["Learn SEO basics", "Create a content calendar", "Measure campaigns with analytics"],
        "projects": ["Social media campaign plan", "SEO audit for a website"],
    },
    "UI/UX Designer": {
        "desc": "Design clear, user-friendly interfaces and test prototypes with real users.",
        "skills": ["Figma", "UI/UX", "User Research", "Wireframes", "Prototyping"],
        "roadmap": ["Study design principles", "Create wireframes", "Test prototypes and improve them"],
        "projects": ["Mobile app redesign", "College website prototype"],
    },
    "Blockchain Developer": {
        "desc": "Build decentralized applications, smart contracts, and blockchain solutions.",
        "skills": ["Blockchain", "JavaScript", "Smart Contracts", "Security", "Web Dev"],
        "roadmap": ["Learn blockchain basics", "Write smart contracts", "Build a simple dApp"],
        "projects": ["Voting smart contract", "Certificate verification dApp"],
    },
    "Product Manager": {
        "desc": "Plan products, prioritize features, and coordinate teams to solve user problems.",
        "skills": ["Leadership", "Communication", "Research", "Decision Making", "Analytics"],
        "roadmap": ["Learn product thinking", "Write user stories", "Practice roadmap prioritization"],
        "projects": ["Product requirement document", "Feature prioritization case study"],
    },
    "Finance Analyst": {
        "desc": "Use financial data to support budgeting, forecasting, valuation, and risk decisions.",
        "skills": ["Excel", "Accounting", "Financial Modelling", "Statistics", "Risk Analysis"],
        "roadmap": ["Strengthen accounting basics", "Practice Excel modelling", "Learn forecasting methods"],
        "projects": ["Budget forecast sheet", "Company ratio analysis"],
    },
    "Data Engineer": {
        "desc": "Create data pipelines, warehouses, and infrastructure for analytics and AI.",
        "skills": ["SQL", "Python", "ETL", "Cloud", "Docker", "Data Pipelines"],
        "roadmap": ["Master SQL", "Build ETL pipelines", "Learn cloud data tools"],
        "projects": ["CSV to database pipeline", "Automated data quality checker"],
    },
    "Prompt Engineer / AI Trainer": {
        "desc": "Design prompts, evaluate AI outputs, and improve generative AI workflows.",
        "skills": ["Prompt Engineering", "Generative AI", "NLP", "Research", "Evaluation"],
        "roadmap": ["Learn LLM basics", "Create prompt test sets", "Evaluate and refine AI responses"],
        "projects": ["AI study assistant prompts", "Customer support chatbot flow"],
    },
    "Sustainability / ESG Consultant": {
        "desc": "Help organizations measure impact, reduce waste, and improve ESG compliance.",
        "skills": ["Research", "Data Analysis", "Reporting", "Sustainability", "Communication"],
        "roadmap": ["Study ESG concepts", "Learn reporting frameworks", "Analyze sustainability metrics"],
        "projects": ["Campus waste audit", "Carbon footprint dashboard"],
    },
    "Network/System Admin": {
        "desc": "Maintain servers, networks, access control, backups, and system uptime.",
        "skills": ["Networking", "Linux", "Monitoring", "Security", "Troubleshooting"],
        "roadmap": ["Learn networking basics", "Practice Linux administration", "Set up monitoring and backups"],
        "projects": ["Home lab server setup", "Network monitoring dashboard"],
    },
}

PERSONALITY_MAP = {
    "Analytical": ["Data Scientist", "Business Analyst", "Finance Analyst", "Data Engineer"],
    "Creative": ["UI/UX Designer", "Digital Marketing & Content Strategist", "Prompt Engineer / AI Trainer"],
    "Leader": ["Product Manager", "Business Analyst", "Cloud Engineer"],
    "Organiser": ["Data Engineer", "Finance Analyst", "Network/System Admin"],
    "Innovator": ["AI/ML Engineer", "Blockchain Developer", "Prompt Engineer / AI Trainer", "Software Developer"],
}

model = None
try:
    model = joblib.load(MODEL_PATH)
    logger.info("ML model loaded.")
except Exception as exc:
    logger.warning("Could not load ML model. Rule engine will still work. %s", exc)


def init_scores():
    return {career: 0.0 for career in CAREERS}


def add(scores, careers, weight):
    for career in careers:
        if career in scores:
            scores[career] += weight


def normalise(scores):
    values = np.array(list(scores.values()), dtype=float)
    total = values.sum()
    if total <= 1e-9:
        return {career: 1.0 / len(scores) for career in scores}
    return {career: float(value) / float(total) for career, value in scores.items()}


def selected_text(items):
    return " ".join(items or [])


def map_interests_to_keywords(selected):
    pool = {
        "Analytical": "data analysis research logic problem solving statistics",
        "Creative": "creativity innovation design art content storytelling",
        "Social": "communication empathy collaboration teaching stakeholders",
        "Enterprising": "leadership business management entrepreneurship strategy",
        "Technical": "technology coding engineering tools systems automation",
        "Organised": "organising precision planning process detail documentation",
        "Innovative": "innovation exploration curiosity new technology experiments",
    }
    return " ".join(pool.get(item, "") for item in selected)


def rule_score(profile):
    scores = init_scores()
    stream = profile.get("stream", "")
    skills = profile.get("skills", [])
    soft = profile.get("soft_skills", [])
    interests = profile.get("interests", [])
    industries = profile.get("industries", [])
    tools = profile.get("tools", [])
    work_pref = profile.get("work_pref", "")
    learning = profile.get("learning_style", "")
    math = profile.get("math_level", "")
    env = profile.get("env_pref", "")
    personality = profile.get("personality", "")

    marks_10 = float(profile.get("marks_10", 0))
    marks_12 = float(profile.get("marks_12", 0))
    cgpa = float(profile.get("cgpa", 0))
    academic_score = (marks_10 + marks_12) / 20.0 + cgpa

    stream_map = {
        "Science": ["Data Scientist", "AI/ML Engineer", "Software Developer", "Data Engineer", "Cybersecurity Specialist"],
        "Engineering": ["Software Developer", "AI/ML Engineer", "Cloud Engineer", "Data Engineer", "Network/System Admin"],
        "Commerce": ["Finance Analyst", "Business Analyst", "Product Manager", "Digital Marketing & Content Strategist"],
        "Arts": ["UI/UX Designer", "Digital Marketing & Content Strategist", "Product Manager", "Sustainability / ESG Consultant"],
        "Management": ["Product Manager", "Business Analyst", "Digital Marketing & Content Strategist", "Finance Analyst"],
        "Others": ["Product Manager", "UI/UX Designer", "Digital Marketing & Content Strategist", "Prompt Engineer / AI Trainer"],
    }
    add(scores, stream_map.get(stream, []), 2.0)

    if academic_score > 17:
        add(scores, ["Data Scientist", "AI/ML Engineer", "Finance Analyst", "Data Engineer", "Software Developer"], 2.4)
    elif academic_score > 15:
        add(scores, ["Business Analyst", "Software Developer", "Product Manager", "Cloud Engineer"], 1.7)
    else:
        add(scores, ["UI/UX Designer", "Digital Marketing & Content Strategist", "Network/System Admin"], 1.4)

    skill_map = {
        "Python": ["Data Scientist", "AI/ML Engineer", "Software Developer", "Data Engineer", "Prompt Engineer / AI Trainer"],
        "Java": ["Software Developer", "Cloud Engineer"],
        "C++": ["Software Developer", "AI/ML Engineer"],
        "JavaScript": ["Software Developer", "UI/UX Designer", "Blockchain Developer"],
        "React": ["Software Developer", "UI/UX Designer"],
        "SQL": ["Data Scientist", "Business Analyst", "Finance Analyst", "Data Engineer"],
        "Excel": ["Business Analyst", "Finance Analyst"],
        "Data Analysis": ["Data Scientist", "Business Analyst", "Sustainability / ESG Consultant"],
        "AI/ML": ["AI/ML Engineer", "Data Scientist"],
        "Deep Learning": ["AI/ML Engineer"],
        "NLP": ["Prompt Engineer / AI Trainer", "AI/ML Engineer", "Data Scientist"],
        "Generative AI": ["Prompt Engineer / AI Trainer", "AI/ML Engineer"],
        "HTML/CSS": ["UI/UX Designer", "Software Developer", "Digital Marketing & Content Strategist"],
        "UI/UX": ["UI/UX Designer", "Product Manager"],
        "Figma": ["UI/UX Designer", "Product Manager"],
        "Graphic Design": ["UI/UX Designer", "Digital Marketing & Content Strategist"],
        "Cloud": ["Cloud Engineer", "Data Engineer", "AI/ML Engineer"],
        "DevOps": ["Cloud Engineer", "Software Developer"],
        "Linux": ["Network/System Admin", "Cloud Engineer", "Cybersecurity Specialist"],
        "Networking": ["Network/System Admin", "Cybersecurity Specialist"],
        "Cybersecurity": ["Cybersecurity Specialist", "Network/System Admin"],
        "Blockchain": ["Blockchain Developer"],
        "Prompt Engineering": ["Prompt Engineer / AI Trainer", "AI/ML Engineer"],
        "Sustainability": ["Sustainability / ESG Consultant"],
    }
    for skill in skills:
        add(scores, skill_map.get(skill, []), 2.2)

    soft_map = {
        "Communication": ["Digital Marketing & Content Strategist", "Business Analyst", "Product Manager", "Sustainability / ESG Consultant"],
        "Leadership": ["Product Manager", "Business Analyst"],
        "Creativity": ["UI/UX Designer", "Digital Marketing & Content Strategist", "Prompt Engineer / AI Trainer"],
        "Problem Solving": ["Data Scientist", "Software Developer", "AI/ML Engineer", "Cybersecurity Specialist"],
        "Teamwork": ["Business Analyst", "Product Manager", "Network/System Admin"],
        "Critical Thinking": ["Data Scientist", "Finance Analyst", "AI/ML Engineer", "Cybersecurity Specialist"],
        "Adaptability": ["Software Developer", "Digital Marketing & Content Strategist", "Cloud Engineer"],
        "Time Management": ["Business Analyst", "Finance Analyst", "Product Manager"],
        "Public Speaking": ["Digital Marketing & Content Strategist", "Business Analyst", "Product Manager"],
        "Design Thinking": ["UI/UX Designer", "Product Manager"],
        "Decision Making": ["Product Manager", "Finance Analyst", "Business Analyst"],
        "Negotiation": ["Product Manager", "Business Analyst"],
        "Research": ["Data Scientist", "AI/ML Engineer", "Sustainability / ESG Consultant", "Prompt Engineer / AI Trainer"],
    }
    for item in soft:
        add(scores, soft_map.get(item, []), 1.6)

    interest_map = {
        "Analytical": ["Data Scientist", "AI/ML Engineer", "Finance Analyst", "Data Engineer", "Business Analyst"],
        "Creative": ["UI/UX Designer", "Digital Marketing & Content Strategist", "Product Manager"],
        "Social": ["Digital Marketing & Content Strategist", "Business Analyst", "Product Manager", "Sustainability / ESG Consultant"],
        "Enterprising": ["Product Manager", "Business Analyst", "Digital Marketing & Content Strategist", "Finance Analyst"],
        "Technical": ["Software Developer", "Cloud Engineer", "Cybersecurity Specialist", "Network/System Admin", "Data Engineer"],
        "Organised": ["Product Manager", "Finance Analyst", "Data Engineer", "Network/System Admin"],
        "Innovative": ["AI/ML Engineer", "Blockchain Developer", "Prompt Engineer / AI Trainer", "Software Developer"],
    }
    for interest in interests:
        add(scores, interest_map.get(interest, []), 2.4)

    industry_map = {
        "Healthcare": ["Data Scientist", "AI/ML Engineer", "Product Manager", "Sustainability / ESG Consultant"],
        "Finance": ["Finance Analyst", "Data Scientist", "Blockchain Developer", "Cybersecurity Specialist"],
        "E-commerce": ["Product Manager", "Software Developer", "Digital Marketing & Content Strategist", "Data Engineer"],
        "Education": ["Digital Marketing & Content Strategist", "Product Manager", "Data Scientist", "Prompt Engineer / AI Trainer"],
        "Media": ["UI/UX Designer", "Digital Marketing & Content Strategist", "Product Manager"],
        "Government": ["Cybersecurity Specialist", "Network/System Admin", "Business Analyst", "Sustainability / ESG Consultant"],
        "Manufacturing": ["Data Engineer", "Cloud Engineer", "AI/ML Engineer"],
        "Sustainability": ["Sustainability / ESG Consultant", "Product Manager", "Data Scientist"],
        "Startups": ["Product Manager", "Software Developer", "UI/UX Designer", "Prompt Engineer / AI Trainer"],
    }
    for industry in industries:
        add(scores, industry_map.get(industry, []), 1.5)

    tool_map = {
        "Git": ["Software Developer", "Data Engineer", "Cloud Engineer"],
        "Docker": ["Cloud Engineer", "Data Engineer", "Software Developer"],
        "Kubernetes": ["Cloud Engineer"],
        "AWS": ["Cloud Engineer", "Data Engineer", "AI/ML Engineer"],
        "Azure": ["Cloud Engineer", "Data Engineer"],
        "GCP": ["Cloud Engineer", "Data Engineer"],
        "Power BI": ["Business Analyst", "Finance Analyst"],
        "Tableau": ["Business Analyst", "Data Scientist"],
        "Figma": ["UI/UX Designer", "Product Manager"],
        "Adobe": ["UI/UX Designer", "Digital Marketing & Content Strategist"],
        "Google Analytics": ["Digital Marketing & Content Strategist", "Product Manager"],
        "Excel": ["Business Analyst", "Finance Analyst"],
    }
    for tool in tools:
        add(scores, tool_map.get(tool, []), 1.4)

    work_map = {
        "Analyse": ["Data Scientist", "AI/ML Engineer", "Finance Analyst", "Data Engineer", "Business Analyst"],
        "Create": ["UI/UX Designer", "Digital Marketing & Content Strategist", "Prompt Engineer / AI Trainer"],
        "Manage": ["Product Manager", "Business Analyst"],
        "Support": ["Network/System Admin", "Cybersecurity Specialist", "Business Analyst"],
        "Build": ["Software Developer", "Data Engineer", "Cloud Engineer", "Blockchain Developer"],
    }
    add(scores, work_map.get(work_pref, []), 2.5)

    if learning == "Hands-on":
        add(scores, ["Software Developer", "Cloud Engineer", "Data Engineer", "Network/System Admin", "UI/UX Designer"], 1.0)
    elif learning == "Reading":
        add(scores, ["Data Scientist", "AI/ML Engineer", "Finance Analyst", "Sustainability / ESG Consultant"], 1.0)
    elif learning == "Group":
        add(scores, ["Product Manager", "Business Analyst", "Digital Marketing & Content Strategist"], 1.0)
    elif learning == "Self-paced":
        add(scores, ["Software Developer", "Prompt Engineer / AI Trainer", "Data Scientist"], 0.8)

    if math == "High":
        add(scores, ["Data Scientist", "AI/ML Engineer", "Finance Analyst", "Data Engineer"], 1.8)
    elif math == "Medium":
        add(scores, ["Business Analyst", "Software Developer", "Product Manager"], 1.0)
    elif math == "Low":
        add(scores, ["UI/UX Designer", "Digital Marketing & Content Strategist", "Product Manager"], 1.0)

    env_map = {
        "Startup": ["Product Manager", "Software Developer", "UI/UX Designer", "Prompt Engineer / AI Trainer"],
        "MNC": ["Cloud Engineer", "Data Engineer", "Finance Analyst", "Business Analyst"],
        "Government": ["Cybersecurity Specialist", "Network/System Admin", "Business Analyst", "Sustainability / ESG Consultant"],
        "Freelance": ["UI/UX Designer", "Digital Marketing & Content Strategist", "Software Developer", "Prompt Engineer / AI Trainer"],
        "Research": ["Data Scientist", "AI/ML Engineer", "Sustainability / ESG Consultant"],
    }
    add(scores, env_map.get(env, []), 1.4)
    add(scores, PERSONALITY_MAP.get(personality, []), 1.4)
    return scores


def ml_probability(profile):
    if model is None:
        return {career: 0.0 for career in CAREERS}

    text_combined = " ".join(
        [
            selected_text(profile.get("skills", [])),
            selected_text(profile.get("soft_skills", [])),
            map_interests_to_keywords(profile.get("interests", [])),
            selected_text(profile.get("tools", [])),
            selected_text(profile.get("industries", [])),
            profile.get("work_pref", ""),
            profile.get("learning_style", ""),
            profile.get("math_level", ""),
            profile.get("env_pref", ""),
        ]
    ).strip()

    row = pd.DataFrame(
        [
            {
                "stream": profile.get("stream", ""),
                "marks_10": float(profile.get("marks_10", 0)),
                "marks_12": float(profile.get("marks_12", 0)),
                "cgpa": float(profile.get("cgpa", 0)),
                "text_combined": text_combined,
                "personality": profile.get("personality", ""),
            }
        ]
    )

    probabilities = model.predict_proba(row)[0]
    output = {career: 0.0 for career in CAREERS}
    for class_name, probability in zip(model.classes_, probabilities):
        if class_name in output:
            output[class_name] = float(probability)
    return normalise(output)


def build_strengths(profile, career):
    selected = set(profile.get("skills", []) + profile.get("soft_skills", []) + profile.get("tools", []))
    matched = [skill for skill in CAREER_INFO[career]["skills"] if skill in selected]
    if profile.get("personality") in ["Analytical", "Creative", "Leader", "Organiser", "Innovator"]:
        matched.append(profile["personality"] + " personality")
    if profile.get("work_pref"):
        matched.append(profile["work_pref"] + " work preference")
    return matched[:4] or ["Balanced profile", "Good learning potential"]


def build_results(profile):
    rule_probs = normalise(rule_score(profile))
    ml_probs = ml_probability(profile)
    ml_weight = 0.42 if model is not None else 0.0
    rule_weight = 1.0 - ml_weight

    combined = {
        career: rule_weight * rule_probs.get(career, 0.0) + ml_weight * ml_probs.get(career, 0.0)
        for career in CAREERS
    }
    top = sorted(combined.items(), key=lambda item: item[1], reverse=True)[:5]

    selected_skills = set(profile.get("skills", []) + profile.get("tools", []) + profile.get("soft_skills", []))
    results = []
    for career, probability in top:
        info = CAREER_INFO[career]
        missing = [skill for skill in info["skills"] if skill not in selected_skills][:4]
        results.append(
            {
                "career": career,
                "confidence": round(probability * 100, 1),
                "desc": info["desc"],
                "strengths": build_strengths(profile, career),
                "next_skills": missing or info["skills"][:3],
                "roadmap": info["roadmap"],
                "projects": info["projects"],
            }
        )
    return results


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/predict_quiz", methods=["POST"])
def predict_quiz():
    form = request.form
    profile = {
        "name": form.get("name", "Student").strip() or "Student",
        "stream": form.get("stream", ""),
        "marks_10": form.get("marks_10", "0"),
        "marks_12": form.get("marks_12", "0"),
        "cgpa": form.get("cgpa", "0"),
        "skills": form.getlist("skills"),
        "soft_skills": form.getlist("soft_skills"),
        "interests": form.getlist("interests"),
        "industries": form.getlist("industries"),
        "tools": form.getlist("tools"),
        "work_pref": form.get("work_pref", ""),
        "learning_style": form.get("learning_style", ""),
        "math_level": form.get("math_level", ""),
        "env_pref": form.get("env_pref", ""),
        "personality": form.get("personality", ""),
    }

    summary = {
        "stream": profile["stream"],
        "interests": ", ".join(profile["interests"]) or "Not selected",
        "skills": ", ".join((profile["skills"] + profile["tools"])[:8]) or "Not selected",
        "model_status": "Hybrid ML + expert rules" if model is not None else "Expert rules only",
    }
    return render_template("result.html", name=profile["name"], results=build_results(profile), summary=summary)


@app.route("/predict", methods=["POST"])
def predict_legacy():
    return predict_quiz()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
