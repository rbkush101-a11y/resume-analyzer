import streamlit as st
from pdf_utils import extract_text
from text_processing import clean_text
from skill_extractor import extract_skills
from matcher import calculate_match
from ai_suggestions import get_suggestions

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])
job_desc = st.text_area("Paste Job Description")

if uploaded_file and job_desc:
    resume_text = extract_text(uploaded_file)
    clean_resume = clean_text(resume_text)

    resume_skills = extract_skills(clean_resume)

    score, matched = calculate_match(resume_skills, job_desc)

    suggestions = get_suggestions(resume_text, job_desc)

    st.subheader("Resume Skills:")
    st.write(resume_skills)

    st.subheader("Match Score:")
    st.write(f"{score}%")

    st.subheader("Matched Skills:")
    st.write(matched)

    st.subheader("AI Suggestions:")
    for s in suggestions:
        st.write("✔", s)