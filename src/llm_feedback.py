import requests


def generate_llm_feedback(resume_text, job_description, match_score, matching_skills, missing_skills):
    prompt = f"""
You are an expert interview coach.

Analyze this candidate's resume against the job description.

Resume:
{resume_text[:3000]}

Job Description:
{job_description[:3000]}

Match Score:
{match_score}%

Matching Skills:
{", ".join(matching_skills) if matching_skills else "None"}

Missing Skills:
{", ".join(missing_skills) if missing_skills else "None"}

Write:
1. Overall Fit
2. Strengths
3. Weaknesses
4. Resume Improvements
5. Interview Advice

Keep it professional, specific, and concise.
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code != 200:
        return "Unable to generate AI feedback. Make sure Ollama is running."

    return response.json()["response"]