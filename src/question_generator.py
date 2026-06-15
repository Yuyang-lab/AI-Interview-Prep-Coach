def generate_technical_questions(skills):
    questions = []

    for skill in skills[:5]:
        questions.append(f"Explain how you have used {skill} in a project.")

    questions.append("Describe your largest technical project.")
    questions.append("How would you debug a production issue?")

    return questions


def generate_behavioral_questions():
    return [
        "Tell me about a time you solved a difficult problem.",
        "Describe a time you worked on a team project.",
        "Tell me about a time you had to learn something quickly.",
        "Describe a time you received feedback and improved your work."
    ]