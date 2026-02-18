import json

def load_career_data():
    with open("career_data.json", "r") as file:
        return json.load(file)

def skill_match(user_skills, role_skills):
    user_set = set(skill.lower() for skill in user_skills)
    role_set = set(skill.lower() for skill in role_skills)

    matched_skills = user_set.intersection(role_set)
    match_percentage = int((len(matched_skills) / len(role_set)) * 100)

    missing_skills = list(role_set - user_set)

    return match_percentage, missing_skills
