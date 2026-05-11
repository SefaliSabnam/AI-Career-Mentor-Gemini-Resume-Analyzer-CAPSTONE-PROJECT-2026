import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from PyPDF2 import PdfReader

# Load environment variables
load_dotenv()

# Get Gemini API Key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found in .env file")
    st.stop()

# Configure Gemini
genai.configure(api_key=api_key)

# Load Gemini Model
model = genai.GenerativeModel("gemini-3.1-flash-lite-preview")

# Streamlit Page Config
st.set_page_config(
    page_title="AI Career Mentor",
    page_icon="🚀",
    layout="wide"
)

# App Title
st.title("🚀 AI Career Mentor")
st.subheader("Gemini Resume Analyzer and Interview Coach")

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Choose Feature",
    [
        "Resume Analyzer",
        "Skill Gap Analyzer",
        "Interview Coach",
        "Career Roadmap"
    ]
)

# PDF Text Extraction
def extract_pdf_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text

# Gemini Prompt Function
def ask_gemini(prompt):
    response = model.generate_content(prompt)
    return response.text

# ==============================
# Resume Analyzer
# ==============================
if menu == "Resume Analyzer":

    st.header("📄 Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"]
    )

    job_role = st.text_input(
        "Target Job Role",
        "Cloud DevOps Engineer"
    )

    if uploaded_file and st.button("Analyze Resume"):

        resume_text = extract_pdf_text(uploaded_file)

        prompt = f"""
        You are an expert AI career mentor.

        Analyze this resume for the role:
        {job_role}

        Resume:
        {resume_text}

        Provide:
        1. Resume Summary
        2. ATS Score out of 100
        3. Strong Skills
        4. Missing Skills
        5. Weaknesses
        6. Improvement Suggestions
        7. Best Matching Job Roles
        """

        with st.spinner("Analyzing Resume..."):
            result = ask_gemini(prompt)
            st.markdown(result)

# ==============================
# Skill Gap Analyzer
# ==============================
elif menu == "Skill Gap Analyzer":

    st.header("🧠 Skill Gap Analyzer")

    current_skills = st.text_area(
        "Enter Current Skills"
    )

    target_role = st.text_input(
        "Target Role",
        "AI Engineer"
    )

    if st.button("Analyze Skills"):

        prompt = f"""
        Current Skills:
        {current_skills}

        Target Role:
        {target_role}

        Provide:
        1. Matching Skills
        2. Missing Skills
        3. Tools To Learn
        4. Certifications To Learn
        5. Learning Roadmap
        6. Project Recommendations
        """

        with st.spinner("Analyzing Skills..."):
            result = ask_gemini(prompt)
            st.markdown(result)

# ==============================
# Interview Coach
# ==============================
elif menu == "Interview Coach":

    st.header("🎤 Interview Coach")

    role = st.text_input(
        "Interview Role",
        "DevOps Engineer"
    )

    question_type = st.selectbox(
        "Question Type",
        [
            "Technical",
            "HR",
            "Scenario-Based",
            "Project-Based"
        ]
    )

    if st.button("Generate Questions"):

        prompt = f"""
        Generate 10 {question_type} interview questions
        for {role}.

        Include:
        1. Question
        2. Sample Answer
        3. Explanation
        """

        with st.spinner("Generating Questions..."):
            result = ask_gemini(prompt)
            st.markdown(result)

# ==============================
# Career Roadmap
# ==============================
elif menu == "Career Roadmap":

    st.header("🛣️ Career Roadmap")

    goal = st.text_input(
        "Career Goal",
        "Become AI Cloud Engineer"
    )

    duration = st.selectbox(
        "Duration",
        [
            "30 Days",
            "60 Days",
            "90 Days"
        ]
    )

    if st.button("Generate Roadmap"):

        prompt = f"""
        Create a {duration} roadmap for:
        {goal}

        Include:
        1. Weekly Learning Plan
        2. Tools To Learn
        3. Certifications
        4. Projects To Build
        5. Interview Preparation Plan
        """

        with st.spinner("Generating Roadmap..."):
            result = ask_gemini(prompt)
            st.markdown(result)