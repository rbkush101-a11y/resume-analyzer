SKILLS_DB = [
    "python", "java", "sql", "aws", "html", "css", "javascript",
    "react", "nodejs", "mongodb", "express", "git"
]

def extract_skills(text):
    found_skills = []
    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)
    return found_skills