import re

def clean_text(text):
    """Normalize resume text for keyword matching."""
    if not text:
        return ""


    text = text.lower()

    # Keep common skill punctuation needed for matching tokens like node.js
    # Replace most punctuation with spaces (instead of deleting), to avoid word merging.
    text = re.sub(r"[^a-z0-9\s\.+-]", " ", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text

