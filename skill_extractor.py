SKILLS_DB = [
    "python", "java", "sql", "aws", "html", "css", "javascript",
    "react", "nodejs", "mongodb", "express", "git"
]

_SKILL_ALIASES = {
    # normalize common punctuation variations
    "nodejs": ["node.js", "node js"],
    "javascript": ["java script"],
    "mongodb": ["mongo db"],
    "express": ["expressjs"],
}


def _normalize(text: str) -> str:
    return (text or "").lower()


def extract_skills(text):
    """Extract skills using simple normalized keyword and alias matching."""
    t = _normalize(text)

    found = []
    for skill in SKILLS_DB:
        if skill in t:
            found.append(skill)
            continue

        for alias in _SKILL_ALIASES.get(skill, []):
            if alias in t:
                found.append(skill)
                break

    # Dedupe while preserving order
    seen = set()
    result = []
    for s in found:
        if s not in seen:
            seen.add(s)
            result.append(s)
    return result

