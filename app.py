import streamlit as st
from PyPDF2 import PdfReader
import re
import time
from difflib import SequenceMatcher
from fpdf import FPDF

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Smart ATS v3", layout="centered")

# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(-45deg,#ff9a9e,#fad0c4,#a1c4fd,#c2e9fb);
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
    font-family: Segoe UI;
}
@keyframes gradientBG {
    0%{background-position:0% 50%}
    50%{background-position:100% 50%}
    100%{background-position:0% 50%}
}
.glass-card{
    background:rgba(255,255,255,0.9);
    padding:25px;
    border-radius:20px;
    margin-bottom:25px;
}
.skill-chip{
    display:inline-block;
    margin:5px;
    padding:6px 15px;
    border-radius:20px;
}
.match{background:#d4edda;color:#155724}
.miss{background:#f8d7da;color:#721c24}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<h1 style='text-align:center'>🤖 Smart ATS v3</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center'>Auto-Rewrite • Section Score • Fuzzy Match</p>", unsafe_allow_html=True)

# ---------------- INPUT ----------------
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
resume_file = st.file_uploader("📎 Upload Resume (PDF)", type=["pdf"])
resume_text = st.text_area("✍️ Or Paste Resume Text", height=150)
job_desc = st.text_area("📋 Paste Job Description", height=150)
st.markdown("</div>", unsafe_allow_html=True)

# ---------------- SKILL ALIASES ----------------
SKILLS = {
    "html":["html"],
    "css":["css"],
    "javascript":["javascript","js","java script"],
    "react":["react","reactjs","react.js"],
    "nodejs":["node","nodejs","node js","node.js"],
    "python":["python"],
    "java":["java"],
    "sql":["sql"],
    "genai":["genai","generative ai"],
    "machine learning":["machine learning","ml"],
    "git":["git"],
    "github":["github"]
}

# ---------------- FUNCTIONS ----------------
def extract_pdf(file):
    reader = PdfReader(file)
    return " ".join([p.extract_text() or "" for p in reader.pages]).lower()

def clean(text):
    return re.sub(r"[^a-zA-Z,. ]"," ",text.lower())

def fuzzy(a,b):
    return SequenceMatcher(None,a,b).ratio()

def extract_skills(text):
    found=set()
    words=re.split(r"[,\n ]+",text)
    for w in words:
        for k,v in SKILLS.items():
            for alias in v:
                if fuzzy(w,alias)>0.85:
                    found.add(k)
    for k,v in SKILLS.items():
        for alias in v:
            if " " in alias and alias in text:
                found.add(k)
    return list(found)

def section_score(resume,skills):
    score=0
    for s in skills:
        if s in resume:
            score+=1
    return int((score/max(len(skills),1))*100)

# ---------------- RUN ATS ----------------
if st.button("🚀 Run Smart ATS v3"):

    if resume_file:
        resume_text=extract_pdf(resume_file)

    if not resume_text or not job_desc:
        st.warning("Upload resume & JD both")
        st.stop()

    resume=clean(resume_text)
    jd=clean(job_desc)

    jd_skills=extract_skills(jd)
    resume_skills=extract_skills(resume)

    matched=[s for s in jd_skills if s in resume_skills]
    missing=[s for s in jd_skills if s not in resume_skills]

    final_score=int((len(matched)/max(len(jd_skills),1))*100)

    # ---------------- FINAL SCORE ----------------
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📊 Final ATS Score")
    st.markdown(f"<h1 style='text-align:center'>{final_score}%</h1>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- SECTION SCORE ----------------
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📊 Section-wise ATS Score")
    st.write("Skills:", section_score(resume,jd_skills),"%")
    st.write("Experience:", 70 if "experience" in resume else 40,"%")
    st.write("Projects:", 70 if "project" in resume else 30,"%")
    st.write("Education:", 80 if "education" in resume else 40,"%")
    st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- SKILLS ----------------
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("🧩 Skill Match Overview")
    for s in jd_skills:
        cls="match" if s in matched else "miss"
        st.markdown(f"<span class='skill-chip {cls}'>{s}</span>",unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- AUTO REWRITE ----------------
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("🌟 Resume Auto-Rewrite (Copy Ready)")
    if missing:
        for m in missing:
            st.code(f"• Implemented {m} in real-world projects following best practices.")
    else:
        st.success("Resume already optimized 🔥")
    st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- AI SUGGESTIONS ----------------
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("🤖 Smart ATS Suggestions")
    if final_score<50:
        st.write("• Add core technical skills first")
    elif final_score<80:
        st.write("• Improve skill placement in experience")
    else:
        st.write("• Resume is highly ATS friendly")
    st.write("• Avoid tables & icons")
    st.write("• Use standard headings")
    st.markdown("</div>", unsafe_allow_html=True)
