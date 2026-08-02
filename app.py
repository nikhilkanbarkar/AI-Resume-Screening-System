import json
import streamlit as st

from resume_parser import ResumeParser
from jd_matcher import JDMatcher
from llm import LLMService
from utils import clean_text, validate_jd

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screening System")

uploaded_resume = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description",
    height=250
)

analyze = st.button(
    "Analyze Resume",
    use_container_width=True
)

if analyze:

    try:

        if uploaded_resume is None:
            st.error("Please upload Resume.")
            st.stop()

        validate_jd(job_description)

        parser = ResumeParser()

        resume_text = parser.extract_text(uploaded_resume)

        resume_text = clean_text(resume_text)

        matcher = JDMatcher()

        keyword_score = matcher.calculate_match(
            resume_text,
            job_description
        )

        llm = LLMService()

        with st.spinner("Analyzing Resume..."):

            response = llm.analyze_resume(
                resume_text,
                job_description
            )

        data = json.loads(response)

        st.success("Analysis Completed")

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Keyword Match",
                f"{keyword_score}%"
            )

        with col2:

            st.metric(
                "AI Match Score",
                f"{data['match_score']}%"
            )

        st.progress(
            int(data["match_score"])
        )

        st.divider()

        st.subheader("Candidate Summary")

        st.write(
            data["candidate_summary"]
        )

        st.divider()

        c1, c2 = st.columns(2)

        with c1:

            st.subheader("Skills Found")

            for skill in data["skills_found"]:
                st.success(skill)

        with c2:

            st.subheader("Missing Skills")

            for skill in data["missing_skills"]:
                st.error(skill)

        st.divider()

        c1, c2 = st.columns(2)

        with c1:

            st.subheader("Strengths")

            for item in data["strengths"]:
                st.success(item)

        with c2:

            st.subheader("Weaknesses")

            for item in data["weaknesses"]:
                st.warning(item)

        st.divider()

        st.subheader("Suggestions")

        for item in data["suggestions"]:
            st.info(item)

        st.divider()

        st.subheader("Final Recommendation")

        if data["recommendation"].lower().startswith("strong"):

            st.success(data["recommendation"])

        elif data["recommendation"].lower().startswith("recommended"):

            st.success(data["recommendation"])

        elif data["recommendation"].lower().startswith("maybe"):

            st.warning(data["recommendation"])

        else:

            st.error(data["recommendation"])

        with st.expander("Extracted Resume Text"):

            st.text_area(
                "",
                resume_text,
                height=350
            )

    except json.JSONDecodeError:

        st.error(
            "LLM did not return valid JSON. Update your prompt."
        )

    except Exception as e:

        st.error(str(e))