from google import genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_portfolio(data):

    prompt = f"""
You are an expert portfolio writer.

Rewrite everything professionally.

Name:
{data.get("full_name", "")}

Title:
{data.get("title", "")}

Bio:
{data.get("bio", "")}

Skills:
{", ".join(data.getlist("skills[]"))}

Education:
{list(zip(
    data.getlist("college[]"),
    data.getlist("degree[]"),
    data.getlist("cgpa[]"),
    data.getlist("passing_year[]")
))}

Projects:
{list(zip(
    data.getlist("project_title[]"),
    data.getlist("project_tech[]"),
    data.getlist("project_desc[]"),
    data.getlist("project_github[]"),
    data.getlist("project_demo[]")
))}

Experience:
{list(zip(
    data.getlist("company[]"),
    data.getlist("role[]"),
    data.getlist("duration[]"),
    data.getlist("description[]")
))}

Achievements:
{data.getlist("achievement[]")}

Return ONLY JSON.

{{
"bio":"",
"projects":[
    {{
        "description":""
    }}
],
"experience":[
    {{
        "description":""
    }}
],
"achievements":[
    {{
        "achievement":""
    }}
]
}}
"""
    print(prompt)
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )
    print(response.text)

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)