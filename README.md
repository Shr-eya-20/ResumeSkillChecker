# 🤖 Smart ATS – Resume Analyzer & Optimizer

A smart Applicant Tracking System (ATS) built using **Python & Streamlit** that analyzes resumes against job descriptions using **fuzzy matching**, **section-wise scoring**, and **auto resume rewrite suggestions** — all **without using any paid AI APIs**.

---

## 🚀 Features

- 📊 **Overall ATS Score**
- 📂 **Section-wise Scoring**
  - Skills
  - Experience
  - Projects
  - Education
- 🧠 **Fuzzy Skill Matching**
  - Handles variations like `reactjs ≈ react`, `node js ≈ nodejs`
- 🌟 **Resume Auto-Rewrite Suggestions**
- 🤖 **AI-based Resume Improvement Tips (Rule-Based)**
- 📄 **PDF Resume Upload Support**
- 💯 Beginner-friendly & Fully Free

---

## 🛠️ Tech Stack

- Python
- Streamlit
- PyPDF2
- FPDF
- Regex
- Difflib (Fuzzy Matching)

---


## ⚙️ Installation & Run Locally

```bash
git clone https://github.com/your-username/smart-ats.git
cd smart-ats
pip install -r requirements.txt
streamlit run app.py
