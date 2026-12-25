import os
import streamlit as st
import PyPDF2
import google.generativeai as genai

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyzer")
st.caption("Upload a PDF resume and compare it with a job description.")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.warning("Add GEMINI_API_KEY to your environment or .env file before using AI analysis.")

resume_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste the job description", height=220,
    placeholder="Paste the role, required skills, responsibilities and qualifications...")
analyze = st.button("Analyze resume", type="primary", disabled=not (resume_file and job_description.strip()))

def extract_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    return "\n".join(page.extract_text() or "" for page in reader.pages).strip()

if analyze:
    try:
        resume_text = extract_pdf(resume_file)
        if not resume_text:
            st.error("No selectable text found. Try a text-based PDF rather than a scanned image.")
            st.stop()
        if not api_key:
            st.error("Gemini API key is missing. Copy .env.example to .env and add your key.")
            st.stop()
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = f"""
You are a helpful resume reviewer. Evaluate the resume against the job description.
Return:
1. Overall match score out of 100 (explain it is an estimate, not a hiring decision)
2. Matching skills
3. Important missing skills or keywords
4. Specific improvement suggestions
5. Three interview questions to practise.
Be constructive. Do not invent qualifications. Do not infer age, gender, race, religion,
disability, or other protected traits. Keep the response clear and structured.

JOB DESCRIPTION:
{job_description[:12000]}

RESUME:
{resume_text[:18000]}
"""
        with st.spinner("Reviewing your resume..."):
            response = model.generate_content(prompt)
        st.subheader("Analysis")
        st.markdown(response.text)
        st.info("This AI review is an estimate for learning and editing. It is not a hiring decision or guarantee.")
    except Exception as e:
        st.error(f"Could not complete analysis: {e}")
        st.caption("Check your API key, internet connection and PDF file.")
