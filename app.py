import streamlit as st
from transformers import pipeline

# -------------------------------------------------
# Page config
# -------------------------------------------------
st.set_page_config(
    page_title="AI Career Guidance System",
    page_icon="🎯",
    layout="centered"
)

# -------------------------------------------------
# Load local LLM (cached)
# -------------------------------------------------
@st.cache_resource
def load_generator():
    return pipeline(
        "text2text-generation",
        model="google/flan-t5-base",
        max_length=120,
        do_sample=False,
        repetition_penalty=2.0
    )

generator = load_generator()

# -------------------------------------------------
# Career data (MANUAL & EXPLAINABLE)
# -------------------------------------------------
def load_career_data():
    return {
        "Data Analyst": {
            "skills": ["python", "sql", "pandas", "excel", "statistics"]
        },
        "Web Developer": {
            "skills": ["html", "css", "javascript", "python"]
        },
        "Machine Learning Engineer": {
            "skills": ["python", "numpy", "pandas", "scikit-learn"]
        },
        "DevOps Engineer": {
            "skills": ["devops", "docker", "kubernetes", "linux", "aws", "git"]
        },
        "Cloud Engineer": {
            "skills": ["aws", "azure", "gcp", "linux", "docker", "terraform"]
        }
    }

# -------------------------------------------------
# Skill matching logic (RULE-BASED CORE)
# -------------------------------------------------
def skill_match(user_skills, required_skills):
    user_skills = [s.lower() for s in user_skills]
    required_skills = [s.lower() for s in required_skills]

    matched = list(set(user_skills) & set(required_skills))
    match_percentage = int((len(matched) / len(required_skills)) * 100)
    missing = list(set(required_skills) - set(matched))

    return match_percentage, missing

# -------------------------------------------------
# LLM reasoning (THIS MAKES IT LLM-BASED)
# -------------------------------------------------
def llm_reasoning(matched_roles):
    roles_info = ""

    for r in matched_roles:
        roles_info += f"""
Career Role: {r['role']}
Skill Match: {r['match']}%
Missing Skills: {', '.join(r['missing'])}
"""

    prompt = f"""
You are a career advisor.

Based on the following career options, recommend the best career
for the student.

{roles_info}

Explain:
- Which career is the best choice
- Why it fits the student's skills
- What skills the student should learn next
"""


    return generator(prompt)[0]["generated_text"].strip()

# -------------------------------------------------
# Streamlit UI
# -------------------------------------------------
st.title("AI Career Guidance System")
st.write("Enter your skills to see suitable career paths")

skills_input = st.text_input(
    "Enter your skills (comma separated)",
    placeholder="python,..."
)

# -------------------------------------------------
# Button action
# -------------------------------------------------
if st.button("Analyze Career Options"):

    if skills_input.strip() == "":
        st.warning("Please enter at least one skill.")
    else:
        user_skills = [skill.strip() for skill in skills_input.split(",")]
        career_data = load_career_data()

        matched_roles = []

        # -------- RULE-BASED FILTERING --------
        for role, details in career_data.items():
            match, missing = skill_match(user_skills, details["skills"])

            if match >= 40:
                matched_roles.append({
                    "role": role,
                    "match": match,
                    "missing": missing
                })

        # -------- LLM-BASED REASONING --------
        if matched_roles:
            st.markdown("## 🤖 LLM-Based Career Recommendation")

            with st.spinner("AI reasoning over career options..."):
                final_decision = llm_reasoning(matched_roles)

            st.write(final_decision)

            # Transparency for interviews
            with st.expander("🔍 Shortlisted Roles (Rule-Based)"):
                for r in matched_roles:
                    st.write(
                        f"- {r['role']} | Match: {r['match']}% | Missing: {', '.join(r['missing'])}"
                    )

        else:
            st.info("No strong match found. Try adding more relevant skills.")
