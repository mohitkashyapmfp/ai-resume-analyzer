from skills_db import SKILLS

TARGET_SKILLS = [
    "python",
    "fastapi",
    "docker",
    "aws",
    "git",
    "github",
    "mysql",
    "rest api"
]

def analyze_resume(text):

    text_lower = text.lower()

    found_skills = [
        skill
        for skill in SKILLS
        if skill in text_lower
    ]

    missing_keywords = [
        skill
        for skill in TARGET_SKILLS
        if skill not in found_skills
    ]

    score = min(len(found_skills) * 5, 100)

    suggestions = []

    if score < 60:
        suggestions.append(
            "Add more relevant technical skills"
        )

    if missing_keywords:
        suggestions.append(
            "Include ATS keywords missing from resume"
        )

    suggestions.append(
        "Add quantified achievements"
    )

    return {
        "skills_found": found_skills,
        "missing_keywords": missing_keywords,
        "ats_score": score,
        "suggestions": suggestions
    }