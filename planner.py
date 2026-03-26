import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def generate_study_plan(subjects, exam_date, hours_per_day):
    prompt = f"""
    Create a structured study plan.
    Subjects: {subjects}
    Exam Date: {exam_date}
    Available Hours per Day: {hours_per_day}

    Break into daily schedule.
    Include revision time.
    Prioritize weak subjects.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content
