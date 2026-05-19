def get_suggestions(resume_text, job_desc):
    suggestions = []

    job_desc = job_desc.lower()
    resume_text = resume_text.lower()

    if "react" in job_desc and "react" not in resume_text:
        suggestions.append("Add React projects")

    if "javascript" in job_desc and "javascript" not in resume_text:
        suggestions.append("Improve JavaScript skills")

    if "project" not in resume_text:
        suggestions.append("Add 2-3 strong projects")

    if "git" not in resume_text:
        suggestions.append("Learn Git and GitHub")

    return suggestions