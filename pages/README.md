# 📄 AI-Powered Resume Analyzer

An intelligent resume analysis application built using Python, Streamlit, and Machine Learning techniques.

## 🚀 Project Overview

AI Resume Analyzer helps job seekers evaluate their resumes against job descriptions. It provides an estimated ATS score, identifies matching and missing skills, and suggests areas for improvement.

## ✨ Key Features

- User Registration and Login
- Secure Password Hashing using Bcrypt
- PDF Resume Upload and Text Extraction
- ATS Score Estimation
- Resume and Job Description Similarity
- Matched and Missing Skills Detection
- Resume Analysis History
- SQLite Database Integration
- Admin Dashboard
- User and Resume Upload Statistics
- CSV Export of Records

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Scikit-learn
- PyMuPDF
- Bcrypt
- Matplotlib / Plotly

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── database.py
├── resume_analyzer.py
├── requirements.txt
├── resume_analyzer.db
│
├── pages/
│   ├── 1_Resume_Analyzer.py
│   ├── 2_Analysis_History.py
│   ├── 3_About.py
│   └── 4_Admin_Dashboard.py
│
└── venv/
```

## ⚙️ Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python -m streamlit run app.py
```

## 🎯 Objective

To simplify resume evaluation and help candidates improve their job application readiness through automated resume analysis.

## 👩‍💻 Developed Using

Python | Streamlit | Machine Learning | SQLite