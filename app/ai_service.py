import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")


def generate_study_plan(weak_topics, difficulty):

    prompt = f"""
A student completed an adaptive GRE-style test.

Weak topics:
{weak_topics}

Highest difficulty reached:
{difficulty}

Create a simple 3 step study plan to improve the student’s performance.
"""

    response = model.generate_content(prompt)

    return response.text