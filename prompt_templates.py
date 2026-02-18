from langchain_core.prompts import PromptTemplate

career_prompt = PromptTemplate(
    input_variables=["role", "match", "missing_skills"],
    template="""
You are an AI career advisor.

Career Role: {role}
Skill Match Percentage: {match}%
Missing Skills: {missing_skills}

Tasks:
1. Explain why this career suits the user.
2. Suggest a 3-month learning roadmap.
3. Recommend 2 practical projects.

Keep the response simple, structured, and beginner-friendly.
"""
)
