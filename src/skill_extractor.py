def load_skills(path="data/skills.txt"):
    with open(path, "r") as file:
        return [line.strip() for line in file if line.strip()]


def load_keywords(path="data/keywords.txt"):
    with open(path, "r") as file:
        return [line.strip() for line in file if line.strip()]


def extract_skills(text, skills):
    found_skills = []

    text_lower = text.lower()

    for skill in skills:
        if skill.lower() in text_lower:
            found_skills.append(skill)

    return found_skills