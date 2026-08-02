<div align="center">

# 🤖 AI Resume Screening System

### *AI-Powered ATS Resume Analyzer using Python, Streamlit, LangChain & Google Gemini*

<p align="center">

<img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>

<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>

<img src="https://img.shields.io/badge/LangChain-121212?style=for-the-badge"/>

<img src="https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white"/>

<img src="https://img.shields.io/badge/LLM-AI-blueviolet?style=for-the-badge"/>

<img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge"/>

<img src="https://img.shields.io/github/license/yourusername/AI-Resume-Screening-System?style=for-the-badge"/>

</p>

---

### 🚀 Intelligent Resume Screening Powered by Large Language Models

**Analyze resumes, compare them with job descriptions, calculate ATS match scores, identify missing skills, and generate professional hiring recommendations using Google's Gemini AI.**

</div>

---

# 📖 Overview

Recruiters often receive hundreds of resumes for a single position, making manual screening slow and inefficient.

The **AI Resume Screening System** automates the initial screening process using **Large Language Models (LLMs)** and **Natural Language Processing (NLP)** techniques.

The application extracts text from a candidate's resume, compares it against a provided Job Description (JD), calculates an ATS-style keyword match score, and generates an intelligent evaluation including candidate strengths, missing skills, improvement suggestions, and hiring recommendations.

This project demonstrates practical use of **Generative AI**, **Prompt Engineering**, **LangChain**, and **Google Gemini** in a real-world recruitment workflow.

---

# ✨ Key Features

| Feature | Description |
|----------|-------------|
| 📄 Resume Upload | Upload PDF resumes |
| 📝 Resume Parsing | Extract text from PDF resumes |
| 💼 Job Description Input | Paste any job description |
| 🤖 AI Resume Analysis | Analyze using Google Gemini |
| 📊 ATS Match Score | Calculates resume compatibility |
| 🎯 Keyword Matching | Detect matching keywords |
| 🧠 Candidate Summary | Generates AI-based profile summary |
| 💪 Strength Analysis | Highlights candidate strengths |
| ❌ Missing Skills | Identifies missing technical skills |
| 📈 Improvement Suggestions | Suggests resume enhancements |
| 👨‍💼 Hiring Recommendation | AI recommends interview selection |
| ⚡ Fast Processing | Generates results within seconds |
| 🛡 Error Handling | Handles invalid inputs and API errors |
| 🧩 Modular Design | Clean and maintainable architecture |

---

# 🚀 Tech Stack

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python |
| Frontend | Streamlit |
| AI Framework | LangChain |
| LLM | Google Gemini |
| PDF Processing | pypdf |
| Environment Variables | python-dotenv |
| Data Processing | Pandas |
| Text Processing | Regex |
| Version Control | Git |
| Repository Hosting | GitHub |

---

# 🏗️ System Architecture

```mermaid
flowchart TD

A[📄 Resume PDF]

B[Resume Parser]

C[Extract Resume Text]

D[Job Description]

E[Keyword Matching]

F[Google Gemini LLM]

G[AI Resume Analysis]

H[ATS Match Score]

I[Strength Analysis]

J[Missing Skills]

K[Suggestions]

L[Hiring Recommendation]

M[Streamlit Dashboard]

A --> B

B --> C

C --> E

D --> E

E --> F

F --> G

G --> H

G --> I

G --> J

G --> K

G --> L

H --> M

I --> M

J --> M

K --> M

L --> M
```

---

# 🔄 Application Workflow

```mermaid
flowchart LR

A[Upload Resume]

--> B[Extract PDF Text]

--> C[Clean Resume Text]

--> D[Paste Job Description]

--> E[Keyword Matching]

--> F[Gemini AI Analysis]

--> G[ATS Match Score]

--> H[Strengths]

--> I[Missing Skills]

--> J[Suggestions]

--> K[Hiring Recommendation]
```

---

# 📂 Project Structure

```text
AI-Resume-Screening-System/
│
├── app.py
├── main.py
├── llm.py
├── prompts.py
├── resume_parser.py
├── jd_matcher.py
├── utils.py
│
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── sample_resume/
│   └── sample_resume.pdf
│
└── assets/
```

---

# 📁 File Structure Explained

| File | Description |
|------|-------------|
| `app.py` | Main Streamlit application |
| `main.py` | Starts the application |
| `resume_parser.py` | Reads and extracts text from PDF resumes |
| `jd_matcher.py` | Calculates ATS keyword match score |
| `llm.py` | Connects with Google Gemini through LangChain |
| `prompts.py` | Stores AI prompts |
| `utils.py` | Common helper functions |
| `requirements.txt` | Python dependencies |
| `.env.example` | Environment variable template |
| `README.md` | Project documentation |

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Resume-Screening-System.git
```

```bash
cd AI-Resume-Screening-System
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

### Linux / macOS

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a **`.env`** file inside the project root.

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

or

```bash
python main.py
```

---

# 📦 Required Python Packages

```text
streamlit
langchain
langchain-google-genai
google-genai
python-dotenv
pypdf
pandas
```

---

# 💡 How It Works

1. Upload a PDF Resume.
2. Enter the Job Description.
3. Resume text is extracted.
4. Resume is compared with the Job Description.
5. Gemini analyzes both documents.
6. ATS Match Score is calculated.
7. Candidate strengths and missing skills are identified.
8. AI generates suggestions.
9. Final hiring recommendation is displayed.

---

<div align="center">

## ⭐ If you like this project, don't forget to give it a Star!

⬇️ **Continue with Part 2**

</div>

# 🚀 Example Usage

## Step 1 — Upload Resume

Choose a PDF resume from your computer.

---

## Step 2 — Paste Job Description

Paste the complete Job Description into the text area.

Example:

```text
Machine Learning Intern

Requirements:

• Python

• SQL

• Machine Learning

• Scikit-Learn

• Pandas

• NumPy

• Data Analysis

• Git

• Problem Solving

Responsibilities

• Build ML Models

• Data Cleaning

• Model Evaluation

• Visualization
```

---

## Step 3 — Click **Analyze Resume**

The application automatically performs:

- Resume Parsing
- Keyword Matching
- ATS Score Calculation
- AI Resume Analysis
- Hiring Recommendation

---

# 📊 Sample Output

## ATS Match Score

```text
89%
```

---

## Candidate Summary

```text
The candidate demonstrates strong Machine Learning fundamentals with practical
experience in Python, Pandas, NumPy, LangChain, and Google Gemini. The resume
aligns well with the provided Job Description and shows good project exposure.
```

---

## Skills Found

```text
Python

Machine Learning

NumPy

Pandas

Data Analysis

LangChain

Google Gemini

Problem Solving
```

---

## Missing Skills

```text
SQL

Git

Scikit-Learn

Docker
```

---

## Suggestions

```text
✔ Add SQL projects

✔ Mention Git usage

✔ Add Docker knowledge

✔ Include measurable achievements

✔ Improve ATS keywords
```

---

## Recommendation

```text
Recommended for Interview
```

---

# ⚙️ Application Modules

| Module | Responsibility |
|----------|---------------|
| `app.py` | Streamlit User Interface |
| `resume_parser.py` | Reads PDF resumes |
| `jd_matcher.py` | Calculates keyword similarity |
| `llm.py` | Connects to Google Gemini |
| `prompts.py` | Stores AI prompts |
| `utils.py` | Helper functions |

---

# 🧠 ATS Workflow

```mermaid
flowchart LR

A[Resume]

-->

B[Extract Text]

-->

C[Find Keywords]

-->

D[Compare with JD]

-->

E[ATS Score]

-->

F[Result]
```

---

# 🤖 LLM Workflow

```mermaid
flowchart LR

A[Resume Text]

-->

B[Job Description]

-->

C[Prompt Engineering]

-->

D[Google Gemini]

-->

E[AI Analysis]

-->

F[Response]

-->

G[Streamlit Dashboard]
```

---

# 🛡️ Error Handling

The application gracefully handles common errors.

| Error | Solution |
|---------|----------|
| No Resume Uploaded | Shows warning |
| Empty Job Description | Validation message |
| Invalid PDF | Displays error |
| Corrupted PDF | Prevents parsing |
| Invalid API Key | Authentication error |
| Network Failure | Retry message |
| Gemini API Error | User-friendly error |
| Empty Resume | Validation error |

---

# 📈 Future Improvements

- 📄 DOCX Resume Support
- 📑 Multiple Resume Comparison
- 📊 Interactive Analytics Dashboard
- 📥 Export Analysis as PDF
- 📧 Email Report Sharing
- 🌐 Multi-language Resume Support
- 📂 Resume History
- 🧾 Candidate Ranking
- 🔍 Advanced ATS Keyword Engine
- ☁ Cloud Deployment
- 🔐 User Authentication
- 🗄 Database Integration

---

# 🛣️ Project Roadmap

- ✅ Resume Upload
- ✅ PDF Parsing
- ✅ Job Description Input
- ✅ Keyword Matching
- ✅ ATS Score
- ✅ Gemini AI Integration
- ✅ Hiring Recommendation
- ⏳ PDF Report Export
- ⏳ Resume Ranking
- ⏳ Authentication
- ⏳ Database Support
- ⏳ Cloud Deployment

---

# 🤝 Contributing

Contributions are always welcome.

If you'd like to improve this project:

1. Fork the repository

2. Create a new feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Create a Pull Request

---

# 📜 License

This project is licensed under the **MIT License**.

You are free to use, modify, and distribute this project.

---

# 👨‍💻 Author

## Nikhil Kanbarkar

**Electronics & Communication Engineering Student**

**Machine Learning Enthusiast**

**AI Developer**

**Generative AI Learner**

---

# 🌐 Connect With Me

<p align="left">

<a href="https://github.com/yourusername">
<img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github">
</a>

<a href="https://linkedin.com/in/yourprofile">
<img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin">
</a>

<a href="mailto:yourmail@gmail.com">
<img src="https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail">
</a>

</p>

---

# 📊 GitHub Statistics

> Replace **yourusername** with your GitHub username.

<p align="center">

<img src="https://github-readme-stats.vercel.app/api?username=yourusername&show_icons=true&theme=tokyonight" />

<img src="https://github-readme-streak-stats.herokuapp.com/?user=yourusername&theme=tokyonight" />

<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=yourusername&layout=compact&theme=tokyonight"/>

</p>

---

# 🌟 Why This Project?

This project demonstrates practical skills in:

- Artificial Intelligence
- Large Language Models (LLMs)
- Prompt Engineering
- LangChain
- Google Gemini API
- Resume Parsing
- ATS-Based Screening
- Streamlit Application Development
- Modular Python Programming
- Git & GitHub

It serves as a strong portfolio project for students and professionals pursuing careers in **Artificial Intelligence**, **Machine Learning**, **Generative AI**, and **Python Development**.

---

# 🙏 Acknowledgements

Special thanks to the open-source community and the amazing technologies that made this project possible.

- Python
- Streamlit
- LangChain
- Google Gemini
- Google GenAI SDK
- PyPDF
- Pandas
- GitHub

---

<div align="center">

## ⭐ Star this repository if you found it helpful!

**Made with ❤️ using Python, Streamlit, LangChain & Google Gemini**

</div>