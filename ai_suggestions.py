import os
import json

from openai import OpenAI


def _heuristic_suggestions(resume_text, job_desc):
    suggestions = []

    job_desc_l = (job_desc or "").lower()
    resume_text_l = (resume_text or "").lower()

    if "react" in job_desc_l and "react" not in resume_text_l:
        suggestions.append("Add React projects")

    if "javascript" in job_desc_l and "javascript" not in resume_text_l:
        suggestions.append("Improve JavaScript skills")

    if "project" not in resume_text_l:
        suggestions.append("Add 2-3 strong projects")

    if "git" not in resume_text_l:
        suggestions.append("Learn Git and GitHub")

    if not suggestions:
        suggestions.append("Tailor your resume to the job description using relevant keywords and measurable impact")

    return suggestions


def get_suggestions(resume_text, job_desc):
    """Return a list of actionable resume improvements.

    Uses OpenAI when OPENAI_API_KEY is available; otherwise falls back to heuristics.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return _heuristic_suggestions(resume_text, job_desc)

    client = OpenAI(api_key=api_key)

    prompt = f"""You are an expert resume coach.

Given the resume text and the target job description, provide improvement suggestions.
Rules:
- Be specific to the job description.
- Output ONLY valid JSON with this schema:
  {{"summary": string, "suggestions": [string, ...]}}
- Suggestions should be actionable bullets (e.g., add quantified metrics, reorder sections, emphasize X).

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_desc}
"""

    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )


        content = resp.choices[0].message.content.strip()
        data = json.loads(content)
        suggestions = data.get("suggestions", [])

        # Safety: guarantee list of strings
        suggestions = [str(s) for s in suggestions if str(s).strip()]
        if not suggestions:
            return _heuristic_suggestions(resume_text, job_desc)
        return suggestions[:10]
    except Exception:
        return _heuristic_suggestions(resume_text, job_desc)

