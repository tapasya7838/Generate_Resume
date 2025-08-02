import streamlit as st
from templates import get_resume_template, get_cover_letter_template

st.set_page_config(page_title="Resume Generator", layout="centered")
st.title("📄 Resume & Cover Letter Generator")

with st.form("user_form"):
    st.subheader("🔽 Enter Your Details")
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    education = st.text_area("Education (e.g., B.Tech in CSE, XYZ University)")
    experience = st.text_area("Work Experience (e.g., 6 months internship at ABC Corp.)")
    skills = st.text_area("Skills (comma-separated)")
    job_description = st.text_area("Paste Job Description (for cover letter)")

    submit = st.form_submit_button("Generate Documents")

if submit:
    user_data = {
        "name": name,
        "email": email,
        "phone": phone,
        "education": education,
        "experience": experience,
        "skills": skills
    }

    st.subheader("📌 Resume")
    resume_output = get_resume_template(user_data)
    st.code(resume_output)

    st.subheader("✉️ Cover Letter")
    letter_output = get_cover_letter_template(user_data, job_description)
    st.code(letter_output)