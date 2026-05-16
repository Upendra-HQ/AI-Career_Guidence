import csv
import random
from pathlib import Path

BASE_DIR = Path(__file__).parent
OUTPUT_PATH = BASE_DIR / "dataset.csv"
RANDOM = random.Random(42)

CAREER_PROFILES = {
    "Data Scientist": {
        "streams": ["Science", "Engineering", "Commerce"],
        "skills": ["Python", "SQL", "Pandas", "NumPy", "Statistics", "Machine Learning", "Data Visualization", "Scikit-learn"],
        "soft": ["Critical Thinking", "Problem Solving", "Research", "Communication"],
        "interests": ["Analytical", "Technical", "Innovative"],
        "tools": ["Tableau", "Power BI", "Jupyter", "Excel"],
        "industries": ["Healthcare", "Finance", "E-commerce", "Education"],
        "work": ["Analyse"],
        "learning": ["Reading", "Self-paced", "Hands-on"],
        "math": ["High"],
        "env": ["MNC", "Research", "Startup"],
        "personality": ["Analytical", "Innovator", "Organiser"],
    },
    "Software Developer": {
        "streams": ["Engineering", "Science", "Commerce"],
        "skills": ["Python", "Java", "C++", "JavaScript", "React", "DSA", "OOP", "Git", "APIs", "HTML/CSS"],
        "soft": ["Problem Solving", "Teamwork", "Adaptability", "Communication"],
        "interests": ["Technical", "Innovative"],
        "tools": ["Git", "Docker", "VS Code"],
        "industries": ["E-commerce", "Education", "Startups", "Finance"],
        "work": ["Build"],
        "learning": ["Hands-on", "Self-paced"],
        "math": ["Medium", "High"],
        "env": ["Startup", "MNC", "Freelance"],
        "personality": ["Analytical", "Innovator", "Leader"],
    },
    "AI/ML Engineer": {
        "streams": ["Engineering", "Science"],
        "skills": ["Python", "AI/ML", "Deep Learning", "TensorFlow", "Keras", "Scikit-learn", "Model Deployment", "NLP"],
        "soft": ["Critical Thinking", "Problem Solving", "Research", "Teamwork"],
        "interests": ["Analytical", "Technical", "Innovative"],
        "tools": ["AWS", "Docker", "Jupyter", "Git"],
        "industries": ["Healthcare", "Manufacturing", "Education", "Startups"],
        "work": ["Analyse", "Build"],
        "learning": ["Reading", "Hands-on", "Self-paced"],
        "math": ["High"],
        "env": ["Research", "Startup", "MNC"],
        "personality": ["Innovator", "Analytical"],
    },
    "Business Analyst": {
        "streams": ["Commerce", "Management", "Science"],
        "skills": ["Excel", "SQL", "Power BI", "Dashboards", "Reporting", "Data Analysis", "Communication"],
        "soft": ["Communication", "Critical Thinking", "Problem Solving", "Public Speaking"],
        "interests": ["Analytical", "Social", "Enterprising", "Organised"],
        "tools": ["Power BI", "Tableau", "Excel"],
        "industries": ["Finance", "E-commerce", "Government", "Education"],
        "work": ["Analyse", "Manage"],
        "learning": ["Group", "Reading"],
        "math": ["Medium", "High"],
        "env": ["MNC", "Government", "Startup"],
        "personality": ["Analytical", "Leader", "Organiser"],
    },
    "Cybersecurity Specialist": {
        "streams": ["Engineering", "Science"],
        "skills": ["Cybersecurity", "Networking", "Linux", "Security", "Risk Analysis", "Python", "Monitoring"],
        "soft": ["Problem Solving", "Critical Thinking", "Research", "Adaptability"],
        "interests": ["Technical", "Analytical", "Organised"],
        "tools": ["Linux", "Wireshark", "Git"],
        "industries": ["Finance", "Government", "E-commerce"],
        "work": ["Support", "Analyse"],
        "learning": ["Hands-on", "Reading"],
        "math": ["Medium", "High"],
        "env": ["Government", "MNC"],
        "personality": ["Analytical", "Organiser"],
    },
    "Cloud Engineer": {
        "streams": ["Engineering", "Science"],
        "skills": ["Cloud", "DevOps", "Linux", "Docker", "Kubernetes", "Networking", "Python", "APIs"],
        "soft": ["Problem Solving", "Teamwork", "Adaptability", "Time Management"],
        "interests": ["Technical", "Organised", "Innovative"],
        "tools": ["AWS", "Azure", "GCP", "Docker", "Kubernetes", "Git"],
        "industries": ["E-commerce", "Manufacturing", "Startups"],
        "work": ["Build", "Support"],
        "learning": ["Hands-on", "Self-paced"],
        "math": ["Medium"],
        "env": ["MNC", "Startup"],
        "personality": ["Organiser", "Analytical", "Innovator"],
    },
    "Digital Marketing & Content Strategist": {
        "streams": ["Arts", "Management", "Commerce"],
        "skills": ["SEO", "Content", "Social Media", "Google Ads", "Analytics", "Creativity", "HTML/CSS"],
        "soft": ["Communication", "Creativity", "Public Speaking", "Adaptability"],
        "interests": ["Creative", "Social", "Enterprising"],
        "tools": ["Google Analytics", "Adobe", "Canva"],
        "industries": ["Media", "E-commerce", "Education", "Startups"],
        "work": ["Create", "Manage"],
        "learning": ["Group", "Self-paced"],
        "math": ["Low", "Medium"],
        "env": ["Freelance", "Startup", "MNC"],
        "personality": ["Creative", "Leader"],
    },
    "UI/UX Designer": {
        "streams": ["Arts", "Management", "Engineering"],
        "skills": ["UI/UX", "Figma", "Wireframes", "User Research", "Prototyping", "Graphic Design", "HTML/CSS"],
        "soft": ["Creativity", "Communication", "Design Thinking", "Research"],
        "interests": ["Creative", "Social", "Organised"],
        "tools": ["Figma", "Adobe", "Canva"],
        "industries": ["Media", "E-commerce", "Education", "Startups"],
        "work": ["Create"],
        "learning": ["Hands-on", "Group"],
        "math": ["Low", "Medium"],
        "env": ["Freelance", "Startup", "MNC"],
        "personality": ["Creative", "Organiser", "Innovator"],
    },
    "Blockchain Developer": {
        "streams": ["Engineering", "Science"],
        "skills": ["Blockchain", "JavaScript", "Smart Contracts", "Web Dev", "Security", "APIs", "Git"],
        "soft": ["Problem Solving", "Critical Thinking", "Research", "Adaptability"],
        "interests": ["Technical", "Innovative", "Analytical"],
        "tools": ["Git", "Docker", "VS Code"],
        "industries": ["Finance", "Startups", "Government"],
        "work": ["Build"],
        "learning": ["Hands-on", "Self-paced"],
        "math": ["Medium", "High"],
        "env": ["Startup", "Freelance"],
        "personality": ["Innovator", "Analytical"],
    },
    "Product Manager": {
        "streams": ["Management", "Commerce", "Engineering", "Arts"],
        "skills": ["Product Strategy", "Analytics", "User Research", "Communication", "Roadmaps", "Figma"],
        "soft": ["Leadership", "Communication", "Decision Making", "Negotiation", "Public Speaking"],
        "interests": ["Enterprising", "Social", "Creative", "Organised"],
        "tools": ["Figma", "Google Analytics", "Excel"],
        "industries": ["Startups", "E-commerce", "Education", "Healthcare"],
        "work": ["Manage"],
        "learning": ["Group", "Reading"],
        "math": ["Medium"],
        "env": ["Startup", "MNC"],
        "personality": ["Leader", "Organiser", "Innovator"],
    },
    "Finance Analyst": {
        "streams": ["Commerce", "Management", "Science"],
        "skills": ["Excel", "Accounting", "Financial Modelling", "Statistics", "Risk Analysis", "Reporting"],
        "soft": ["Critical Thinking", "Time Management", "Problem Solving", "Communication"],
        "interests": ["Analytical", "Organised", "Enterprising"],
        "tools": ["Excel", "Power BI"],
        "industries": ["Finance", "Government", "E-commerce"],
        "work": ["Analyse"],
        "learning": ["Reading", "Self-paced"],
        "math": ["High", "Medium"],
        "env": ["MNC", "Government"],
        "personality": ["Analytical", "Organiser"],
    },
    "Data Engineer": {
        "streams": ["Engineering", "Science"],
        "skills": ["Python", "SQL", "ETL", "Data Pipelines", "Cloud", "Docker", "Linux", "APIs"],
        "soft": ["Problem Solving", "Critical Thinking", "Time Management", "Teamwork"],
        "interests": ["Technical", "Organised", "Analytical"],
        "tools": ["AWS", "Docker", "Git", "Tableau"],
        "industries": ["E-commerce", "Manufacturing", "Finance", "Healthcare"],
        "work": ["Build", "Analyse"],
        "learning": ["Hands-on", "Self-paced"],
        "math": ["High", "Medium"],
        "env": ["MNC", "Startup"],
        "personality": ["Organiser", "Analytical"],
    },
    "Prompt Engineer / AI Trainer": {
        "streams": ["Science", "Arts", "Engineering", "Management"],
        "skills": ["Prompt Engineering", "Generative AI", "NLP", "Research", "Content", "Evaluation", "Python"],
        "soft": ["Communication", "Creativity", "Research", "Critical Thinking"],
        "interests": ["Creative", "Innovative", "Analytical"],
        "tools": ["Jupyter", "Google Analytics"],
        "industries": ["Education", "Media", "Startups"],
        "work": ["Create", "Analyse"],
        "learning": ["Reading", "Self-paced"],
        "math": ["Medium", "High"],
        "env": ["Startup", "Research", "Freelance"],
        "personality": ["Innovator", "Creative", "Analytical"],
    },
    "Sustainability / ESG Consultant": {
        "streams": ["Science", "Management", "Arts", "Commerce"],
        "skills": ["Sustainability", "Data Analysis", "Reporting", "Research", "Policy", "Excel"],
        "soft": ["Communication", "Research", "Critical Thinking", "Public Speaking"],
        "interests": ["Social", "Analytical", "Organised"],
        "tools": ["Excel", "Power BI"],
        "industries": ["Sustainability", "Government", "Manufacturing", "Healthcare"],
        "work": ["Analyse", "Support"],
        "learning": ["Reading", "Group"],
        "math": ["Medium"],
        "env": ["Government", "MNC", "Research"],
        "personality": ["Analytical", "Organiser", "Leader"],
    },
    "Network/System Admin": {
        "streams": ["Engineering", "Science", "Commerce"],
        "skills": ["Networking", "Linux", "Monitoring", "Security", "Shell", "Cloud", "Troubleshooting"],
        "soft": ["Problem Solving", "Teamwork", "Time Management", "Adaptability"],
        "interests": ["Technical", "Organised"],
        "tools": ["Linux", "AWS"],
        "industries": ["Government", "Education", "E-commerce"],
        "work": ["Support"],
        "learning": ["Hands-on", "Self-paced"],
        "math": ["Medium", "Low"],
        "env": ["Government", "MNC"],
        "personality": ["Organiser", "Analytical"],
    },
}


def pick(items, minimum=1, maximum=3):
    count = RANDOM.randint(minimum, min(maximum, len(items)))
    return RANDOM.sample(items, count)


def marks_for(math_level):
    base = {"High": (78, 99, 8.2, 10.0), "Medium": (68, 92, 7.0, 9.2), "Low": (58, 88, 6.2, 8.7)}[math_level]
    return RANDOM.randint(base[0], base[1]), RANDOM.randint(base[0], base[1]), round(RANDOM.uniform(base[2], base[3]), 2)


def make_row(career, profile):
    math_level = RANDOM.choice(profile["math"])
    marks_10, marks_12, cgpa = marks_for(math_level)
    return {
        "stream": RANDOM.choice(profile["streams"]),
        "marks_10": marks_10,
        "marks_12": marks_12,
        "cgpa": cgpa,
        "skills_text": ", ".join(pick(profile["skills"], 4, 7)),
        "soft_skills": ", ".join(pick(profile["soft"], 2, 4)),
        "interests_text": ", ".join(pick(profile["interests"], 1, 3)),
        "tools_text": ", ".join(pick(profile["tools"], 1, 3)),
        "industries_text": ", ".join(pick(profile["industries"], 1, 3)),
        "work_pref": RANDOM.choice(profile["work"]),
        "learning_style": RANDOM.choice(profile["learning"]),
        "math_level": math_level,
        "env_pref": RANDOM.choice(profile["env"]),
        "personality": RANDOM.choice(profile["personality"]),
        "career_target": career,
    }


def main():
    rows = []
    for career, profile in CAREER_PROFILES.items():
        for _ in range(36):
            rows.append(make_row(career, profile))

    RANDOM.shuffle(rows)
    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows across {len(CAREER_PROFILES)} careers to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
