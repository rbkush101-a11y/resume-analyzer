# TODO - AI Resume Analyzer Upgrade

## Step 1: Add LLM-based suggestions
- Update `ai_suggestions.py` to call OpenAI API for “Improve this resume” suggestions.
- Add safe fallback to existing heuristic suggestions when `OPENAI_API_KEY` is missing or API fails.

## Step 2: Upgrade job description matching
- Update `skill_extractor.py` to improve resume skill detection via normalization and simple variants.
- Update `matcher.py` to compute weighted match score with better normalization and partial matching.

## Step 3: Improve text processing
- Update `text_processing.py` so cleaning preserves tokens needed for skill matching.

## Step 4: Dependencies
- Update `requirements.txt` to include OpenAI SDK.

## Step 5: Smoke test
- Run `pip install -r requirements.txt`.
- Start Streamlit app and verify suggestions + match score work end-to-end.

## Step 6: (Optional) Improve UI
- Add display for LLM summary + bullets.



