# AI Resume Analyzer

A Streamlit app that extracts text from a PDF resume and uses Google's Gemini API to provide a job-description match review, missing keywords and improvement suggestions.

## Features
- PDF resume upload and text extraction
- Job description comparison
- Estimated match score and actionable feedback
- Interview practice questions
- No resume is intentionally stored by this app

## Requirements
- Python 3.10+
- A Gemini API key

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```
Copy `.env.example` to `.env`, add your Gemini key, then:
```bash
# Windows PowerShell
$env:GEMINI_API_KEY="your_key"
# macOS/Linux
export GEMINI_API_KEY="your_key"
streamlit run app.py
```

## Important
AI scores are approximate and may be wrong. Review all suggestions yourself. Do not upload confidential documents unless you are comfortable sending their extracted text to the configured AI provider. Never use an automated score as the sole hiring decision.
