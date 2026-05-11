# AI Career Mentor – Gemini Resume Analyzer & Interview Coach

AI Career Mentor is an AI-powered career guidance web application developed using Streamlit and Google Gemini AI.  
The system analyzes resumes, evaluates ATS compatibility, identifies missing skills, generates interview questions, and provides personalized career guidance for students and professionals.

---

# Project Overview

This project helps users:

- Upload resumes in PDF format
- Analyze resume quality
- Generate ATS score
- Identify missing technical skills
- Improve resume content
- Generate interview questions
- Receive AI-based career guidance

The project uses Google Gemini API for intelligent AI-based resume analysis and interview coaching.

---

# Project Objectives

- Build an AI-powered resume analyzer
- Implement ATS score evaluation
- Generate interview preparation content
- Improve resume quality using AI
- Integrate Gemini API with Streamlit
- Create a modern AI web application
- Develop a portfolio-ready capstone project

---

# Project Features

- Resume PDF Upload
- Resume Parsing
- ATS Score Generation
- Resume Analysis
- Skill Gap Detection
- Resume Improvement Suggestions
- Technical Interview Questions
- HR Interview Questions
- Scenario-Based Questions
- Career Guidance Recommendations
- Streamlit Interactive UI
- Gemini AI Integration

---

# Technology Stack

## Frontend
- Streamlit

## Backend
- Python

## AI Integration
- Google Gemini API
- Google AI Studio

## PDF Processing
- PyPDF2

## Environment Management
- python-dotenv

## Version Control
- Git
- GitHub

---

# Software Requirements

- Python 3.10+
- VS Code
- Git
- GitHub Account
- Google AI Studio Account

---

# Python Libraries Used

```bash
streamlit
google-genai
PyPDF2
python-dotenv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Project Folder Structure

```text
ai-career-mentor/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
├── ai project.drawio.png
└── venv/
```

---

# Project Workflow

```text
User Upload Resume
        ↓
Streamlit Web Interface
        ↓
Resume PDF Parsing
        ↓
Prompt Generation
        ↓
Gemini API Processing
        ↓
AI Resume Analysis
        ↓
ATS Score & Suggestions
        ↓
Interview Questions
        ↓
Career Guidance Output
```

---

# Working Procedure

## Step 1 – User Uploads Resume

The user uploads a resume in PDF format through the Streamlit interface.

---

## Step 2 – Resume Parsing

PyPDF2 extracts text content from the uploaded resume PDF.

---

## Step 3 – Prompt Generation

Dynamic prompts are generated using:
- Resume content
- Career role
- Technical skills
- User inputs

---

## Step 4 – Gemini API Processing

The generated prompt is sent to Gemini AI for intelligent analysis.

Gemini performs:
- Resume evaluation
- ATS analysis
- Skill analysis
- Interview preparation generation
- Career guidance generation

---

## Step 5 – AI Response Generation

Gemini AI generates:
- ATS score
- Resume suggestions
- Missing skills
- Interview questions
- Career recommendations

---

## Step 6 – Display Results

The Streamlit web application displays AI-generated insights in an interactive user interface.

---

# Project Architecture Diagram

## AI Career Mentor – System Workflow

![AI Career Mentor Architecture](ai%20project.drawio.png)

---

## Architecture Flow

1. User uploads resume and provides career inputs.
2. Streamlit frontend collects user data.
3. Resume PDF is processed using PyPDF2.
4. Prompt is generated dynamically.
5. Gemini API analyzes resume and career data.
6. AI-generated response is returned.
7. Results are displayed in Streamlit UI.

---

# Architecture Layers

## AI Layer
- Google AI Studio
- Gemini API Integration

---

## Frontend Layer
- Streamlit Web Interface

---

## Processing Layer
- Resume Parsing
- Prompt Generation
- AI Request Handling

---

## Output Layer
- ATS Score
- Resume Analysis
- Skill Suggestions
- Interview Questions
- Career Roadmap

---

# Gemini API Integration

## Step 1 – Create Gemini API Key

Open Google AI Studio:

```text
https://aistudio.google.com/
```

Create API key from:

```text
Get API Key
```

---

## Step 2 – Create `.env` File

```env
GEMINI_API_KEY=your_api_key_here
```

---

# Streamlit User Interface

The application interface includes:

- Resume Upload Section
- Career Role Input
- Resume Analysis Button
- Interview Question Generator
- Mock Interview Evaluation
- AI Result Display

---

# Main Functionalities

## ATS Score Generation

Evaluates resume compatibility with Applicant Tracking Systems.

---

## Resume Analysis

Analyzes:
- Resume structure
- Technical skills
- Formatting
- Keywords
- Projects
- Experience

---

## Skill Gap Detection

Identifies:
- Missing technologies
- Missing certifications
- Missing frameworks
- Missing tools

---

## Interview Preparation

Generates:
- Technical questions
- HR questions
- Scenario-based questions
- Sample answers

---

# Advantages of the Project

- AI-powered career guidance
- Free Gemini API integration
- Real-time resume evaluation
- User-friendly interface
- Fast analysis process
- Useful for students and professionals
- Portfolio-ready AI capstone project

---

# Future Enhancements

- Voice-based mock interviews
- Resume template generation
- Job recommendation system
- Authentication system
- Database integration
- Multi-language support
- AI career roadmap generation
- LinkedIn profile analyzer

---

# Testing Procedure

## Functional Testing

- Resume upload validation
- PDF extraction testing
- Gemini API response testing
- ATS score generation testing

---

## UI Testing

- Streamlit responsiveness testing
- Button functionality testing
- Result display validation

---

# Deployment Options

The application can be deployed using:

- Streamlit Community Cloud
- Render
- Railway
- Hugging Face Spaces

---

# Run Project Locally

## Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

---

## Open Project Folder

```bash
cd ai-career-mentor
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Streamlit Application

```bash
streamlit run app.py
```

---

## Open Browser

```text
http://localhost:8501
```

---

# GitHub Upload Commands

```bash
git init
git add .
git commit -m "AI Career Mentor Project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

---

# `.gitignore`

```gitignore
venv/
.env
__pycache__/
```

---

# Conclusion

AI Career Mentor is a modern Generative AI application that combines resume analysis, ATS evaluation, and interview coaching into a single intelligent platform.

This project demonstrates practical implementation of:

- Generative AI
- Prompt Engineering
- Streamlit Web Development
- Resume Processing
- AI-based Career Guidance
- Gemini API Integration

The project is highly suitable as a real-time AI capstone project for students and professionals.