from google import genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_roadmap(data):
  
  prompt = f"""
You are an Expert Career Mentor and Learning Architect.

Create a detailed, personalized learning roadmap.

Candidate Details

Target Role:
{data["target_role"]}

Current Skills:
{data["current_skills"]}

Current Level:
{data["current_level"]}

Study Hours:
{data["study_hours"]}

Learning Style:
{data["learning_style"]}

Timeline:
{data["timeline"]} months


Your roadmap should contain between 6 and 10 learning phases.

Each phase should represent approximately one month (or one major milestone).

For EVERY phase include:

- title
- duration
- goal
- description
- weeks (list of 4 weekly tasks)
- resources (list of learning resources)
- practice (list of practice tasks)
- mini_project
- expected_outcome
- status

The status rules are:

- First phase -> progress
- All remaining phases -> upcoming

The response MUST be valid JSON only.

The JSON must have this structure:

title

steps

Each object inside "steps" must contain these keys:

title
duration
goal
description
weeks
resources
practice
mini_project
expected_outcome
status

Requirements

• Tailor the roadmap specifically for the target role.
• Recommend real resources such as FreeCodeCamp, MDN, Coursera, CS50, official documentation, YouTube channels, etc.
• Every phase should become progressively more difficult.
• Mini projects should increase in complexity.
• Expected outcomes should clearly explain what the learner will be able to do after completing the phase.
• Return ONLY valid JSON.
• Do NOT include markdown.
• Do NOT include explanations.
• Do NOT wrap the JSON inside ```json.
"""

  response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

  text = response.text.strip()
  print(text)
  text = text.replace("```json", "").replace("```", "").strip()

  return json.loads(text)
    