import re


def _normalize(text: str) -> str:
    if not text:
        return ""
    # remove punctuation that breaks keyword matching but keep letters/numbers
    text = text.lower()
    text = text.replace(".", " ")
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text.replace(" ", "")


def _tokenize(text: str):
    t = _normalize(text)
    if not t:
        return set()
    return set(re.findall(r"[a-z0-9]+", t))





def calculate_match(resume_skills, job_desc):
    """Return a weighted match score and matched skills.

    Scoring:
    - exact substring of a normalized skill in normalized job_desc => full weight
    - otherwise, if any token in skill matches => partial weight
    """
    if not resume_skills:
        return 0, []

    jd_norm = _normalize(job_desc)
    jd_tokens = _tokenize(job_desc)

    weights = {
        "python": 1.0,
        "java": 0.8,
        "sql": 0.8,
        "aws": 0.9,
        "html": 0.6,
        "css": 0.6,
        "javascript": 0.9,
        "react": 1.0,
        "nodejs": 1.0,
        "mongodb": 0.7,
        "express": 0.7,
        "git": 0.5,
    }

    matched = []
    total_weight = 0.0
    earned = 0.0

    for skill in resume_skills:
        w = weights.get(skill, 0.8)
        total_weight += w

        s_norm = _normalize(skill)
        if s_norm and s_norm in jd_norm:
            matched.append(skill)
            earned += w
            continue

        # partial token match
        s_tokens = _tokenize(skill)
        if s_tokens and (s_tokens & jd_tokens):
            matched.append(skill)
            earned += w * 0.5

    if total_weight <= 0:
        return 0, []

    score = int((earned / total_weight) * 100)
    return score, matched

