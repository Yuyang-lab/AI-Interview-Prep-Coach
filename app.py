import pandas as pd
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

import streamlit as st

from src.pdf_reader import extract_text_from_pdf

from src.matcher import calculate_match_score

from src.skill_extractor import (
    load_skills,
    load_keywords,
    extract_skills
)

from src.question_generator import (
    generate_technical_questions,
    generate_behavioral_questions
)

st.set_page_config(
    page_title="AI Interview Prep Coach",
    layout="wide"
)
st.markdown("""
<style>
.main-title {
    font-size: 42px;
    font-weight: 800;
}
.card {
    padding: 20px;
    border-radius: 12px;
    background-color: #f6f8fa;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">AI Interview Prep Coach</div>',
    unsafe_allow_html=True
)

st.write(
    "Analyze your resume against a job description and generate a personalized interview prep report."
)

col1, col2 = st.columns(2)

with col1:
    resume_file = st.file_uploader(
        "Upload your Resume PDF",
        type=["pdf"]
    )

with col2:
    job_description = st.text_area(
        "Paste the Job Description",
        height=250
    )

def create_pdf_report(report_text):
    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    content = []

    for line in report_text.split("\n"):
        content.append(
            Paragraph(line, styles["BodyText"])
        )

        content.append(
            Spacer(1, 6)
        )

    doc.build(content)

    buffer.seek(0)

    return buffer

if st.button("Analyze"):
    if not resume_file or not job_description:
        st.error("Please upload a resume and paste a job description.")
    else:
        resume_text = extract_text_from_pdf(resume_file)
        skills = load_skills()
        keywords = load_keywords()
        resume_keywords = extract_skills(resume_text, keywords)
        job_keywords = extract_skills(job_description, keywords)

        resume_skills = extract_skills(
            resume_text,
            skills
        )

        job_skills = extract_skills(
            job_description,
            skills
        )

        matching_skills = [
        skill
        for skill in job_skills
        if skill in resume_skills
        ]

        missing_skills = [
            skill
            for skill in job_skills
            if skill not in resume_skills
        ]
        resume_word_count = len(resume_text.split())
        job_word_count = len(job_description.split())

        matched_skills_count = len(matching_skills)
        missing_skills_count = len(missing_skills)

        if job_skills:
            keyword_match_percentage = round(
                (matched_skills_count / len(job_skills)) * 100,
                1
            )
        else:
            keyword_match_percentage = 0

        technical_questions = generate_technical_questions(
            job_skills + job_keywords)
        
        behavioral_questions = generate_behavioral_questions()
        suggestions = []

        if len(resume_skills) < len(job_skills):
            suggestions.append(
                "Consider adding more relevant technical skills that appear in the job description."
            )

        if "Testing" not in resume_skills:
            suggestions.append(
                "Include testing experience such as Pytest, JUnit, or automated testing."
            )

        suggestions.append(
            "Add measurable outcomes to projects (performance improvements, users served, accuracy gains, etc.)."
        )

        suggestions.append(
            "Describe the impact of your projects, not just the technologies used."
        )

        match_score = calculate_match_score(
            resume_text,
            job_description
        )
        st.subheader("Resume-Job Match Score")
        st.metric("Match Score", f"{match_score}%")
        st.progress(match_score / 100)
        chart_data = pd.DataFrame({
            "Category": ["Matched Skills", "Missing Skills"],
            "Count": [matched_skills_count, missing_skills_count]
        })

        st.divider()
        st.subheader("Skills Overview")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Matched Skills", matched_skills_count)

        with col2:
            st.metric("Missing Skills", missing_skills_count)


        st.divider()
        st.subheader("Resume Analysis Summary")

        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.metric("Keyword Match", f"{keyword_match_percentage}%")

        with col2:
            st.metric("Matched Skills", matched_skills_count)

        with col3:
            st.metric("Missing Skills", missing_skills_count)

        with col4:
            st.metric("Resume Words", resume_word_count)

        with col5:
            st.metric("Job Words", job_word_count)


        if match_score >= 75:
            st.success("Strong match. This resume is well aligned with the job description.")
        elif match_score >= 50:
            st.warning("Moderate match. The resume has some alignment but could be improved.")
        else:
            st.error("Low match. The resume may need more targeted keywords and relevant experience.")


        st.divider()
        st.subheader("Strengths")

        if matching_skills:
            for skill in matching_skills:
                st.write(f"- {skill}")
        else:
            st.write("No strong skill matches detected.")

        st.divider()
        st.subheader("Missing Skills")

        if missing_skills:
            for skill in missing_skills:
                st.write(f"- {skill}")
        else:
            st.write("No major missing skills detected.")

        st.divider()
        st.subheader("Resume Suggestions")

        for suggestion in suggestions:
            st.write(f"- {suggestion}")

        feedback_report = f"""
        Overall Assessment:

        Your resume matches approximately {match_score}% of the job requirements.

        You demonstrate strengths in:
        {", ".join(matching_skills) if matching_skills else "No major matching skills detected"}.

        Key skill gaps:
        {", ".join(missing_skills) if missing_skills else "No major skill gaps detected"}.

        To improve your chances, focus on adding missing technologies,
        quantifying project outcomes, and emphasizing project impact.
        """

        st.divider()
        st.subheader("Likely Technical Questions")

        for i, question in enumerate(
            technical_questions,
            1
        ):
            st.write(f"{i}. {question}")

        st.divider()
        st.subheader("Likely Behavioral Questions")

        for i, question in enumerate(
            behavioral_questions,
            1
        ):
            st.write(f"{i}. {question}")
        
        st.divider()
        st.subheader("Final Interview Prep Report")

        st.write(feedback_report)
        download_report = f"""
        AI Interview Prep Coach Report

        Resume-Job Match Score: {match_score}%

        Keyword Match Percentage: {keyword_match_percentage}%

        Resume Word Count: {resume_word_count}
        Job Description Word Count: {job_word_count}

        Matched Skills:
        {", ".join(matching_skills) if matching_skills else "None detected"}

        Missing Skills:
        {", ".join(missing_skills) if missing_skills else "None detected"}

        Resume Suggestions:
        {chr(10).join("- " + suggestion for suggestion in suggestions)}

        Likely Technical Questions:
        {chr(10).join(str(i) + ". " + question for i, question in enumerate(technical_questions, 1))}

        Likely Behavioral Questions:
        {chr(10).join(str(i) + ". " + question for i, question in enumerate(behavioral_questions, 1))}

        Final Feedback:
        {feedback_report}
        """
        
        pdf_file = create_pdf_report(
            download_report
        )
        st.download_button(
            label="Download Interview Prep Report (PDF)",
            data=pdf_file,
            file_name="interview_prep_report.pdf",
            mime="application/pdf"
        )