import os
import json
import time
import random

from dotenv import load_dotenv
from google import genai

# Load .env
load_dotenv()

# Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_career(user_data):

    prompt = f"""
You are an expert Career Counselor.

Analyze the following student profile carefully.

Education:
{user_data["education"]}

Experience:
{user_data["experience"]}

Skills:
{user_data["skills"]}

Career Priorities:
{", ".join(user_data["career_priority"])}

Areas of Interest:
{", ".join(user_data["interests"])}

Personality Traits:
{", ".join(user_data["personality"])}

Preferred Work Mode:
{user_data["work_mode"]}

Preferred Company:
{user_data["company"]}

Higher Studies:
{user_data["higher_studies"]}

Preferred Location:
{user_data["location"]}

Favourite Subjects:
{user_data["subjects"]}

Certificates:
{user_data["certificates"]}

Projects:
{user_data["projects"]}

About Student:
{user_data["about"]}

Recommend the BEST 3 careers.

Return ONLY valid JSON.

{{
  "recommendations":[
    {{
      "title":"",
      "match":95,
      "description":"",
      "why":["","",""],
      "missing_skills":["","",""],
      "salary":"",
      "learning_time":"",
      "difficulty":"",
      "future_demand":"",
      "overview":""
    }}
  ]
}}

Rules:
- Recommend exactly 3 careers.
- Match must be a number between 0 and 100.
- Do NOT write markdown.
- Do NOT write explanations outside JSON.
- Return valid JSON only.
"""

    # ------------------------------------------------
    # Gemini API request with retry
    # ------------------------------------------------

    max_retries = 3

    for attempt in range(max_retries):

        try:

            print(
                f"Gemini request attempt "
                f"{attempt + 1}/{max_retries}"
            )

            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )

            # ----------------------------------------
            # Validate response
            # ----------------------------------------

            if not response or not response.text:
                raise ValueError(
                    "Gemini returned an empty response."
                )

            text = response.text.strip()

            # Remove markdown code fences if Gemini
            # accidentally returns them.
            if text.startswith("```json"):
                text = text[7:]

            elif text.startswith("```"):
                text = text[3:]

            if text.endswith("```"):
                text = text[:-3]

            text = text.strip()

            # ----------------------------------------
            # Convert JSON string to Python dictionary
            # ----------------------------------------

            result = json.loads(text)

            # ----------------------------------------
            # Validate recommendations
            # ----------------------------------------

            recommendations = result.get(
                "recommendations"
            )

            if not isinstance(recommendations, list):
                raise ValueError(
                    "Invalid AI response: "
                    "'recommendations' is not a list."
                )

            if len(recommendations) == 0:
                raise ValueError(
                    "Gemini returned no career recommendations."
                )

            return result

        except Exception as e:

            error_message = str(e)

            print(
                f"Gemini error on attempt "
                f"{attempt + 1}: {error_message}"
            )

            # ----------------------------------------
            # Last attempt
            # ----------------------------------------

            if attempt == max_retries - 1:
                print(
                    "Gemini failed after all retry attempts."
                )

                raise

            # ----------------------------------------
            # Exponential backoff
            #
            # Attempt 1 -> ~2 seconds
            # Attempt 2 -> ~4 seconds
            # Attempt 3 -> ~8 seconds
            # ----------------------------------------

            delay = (2 ** attempt) + random.uniform(0, 1)

            print(
                f"Retrying Gemini in "
                f"{delay:.2f} seconds..."
            )

            time.sleep(delay)