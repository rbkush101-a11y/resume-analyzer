def normalize(text):
    return text.replace(".", "").replace(" ", "").lower()

def calculate_match(resume_skills, job_desc):
    job_desc = normalize(job_desc)

    matched = []
    for skill in resume_skills:
        if normalize(skill) in job_desc:
            matched.append(skill)

    if len(resume_skills) == 0:
        return 0, []

    score = int((len(matched) / len(resume_skills)) * 100)

    return score, matched