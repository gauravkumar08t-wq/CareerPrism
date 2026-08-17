from google import genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_interview_question(role, company, difficulty, category):
    print("Role:", role)
    print("Company:", company)
    print("Difficulty:", difficulty)
    print("Category:", category)

    prompt = f"""
You are a senior interviewer at {company}.

Conduct a realistic interview exactly like {company}.

Target Role:
{role}

Target Company:
{company}

Difficulty:
{difficulty}

Interview Category:
{category}

Your interview style should match {company}.

Examples:

Google:
- Strong problem solving
- DSA
- Clear thinking
- Behavioral questions

Amazon:
- Leadership Principles
- Ownership
- Customer Obsession
- STAR format

Microsoft:
- System design
- Collaboration
- Coding
- Growth mindset

Meta:
- Coding
- Scalability
- Communication

Apple:
- Product thinking
- User experience
- Technical depth

Netflix:
- Culture
- Ownership
- High performance

Adobe:
- Practical coding
- Creativity
- Communication

Oracle:
- SQL
- Database
- Java

IBM:
- Enterprise software
- Problem solving

TCS:
- HR
- Basics of programming
- Projects

Infosys:
- Fundamentals
- OOP
- Aptitude

Accenture:
- Scenario based
- Communication
- Teamwork

Capgemini:
- Coding basics
- Projects
- HR

Wipro:
- Technical basics
- Logical thinking

Cognizant:
- Coding
- Communication

Deloitte:
- Consulting mindset
- Client communication

Goldman Sachs:
- DSA
- OOP
- SQL
- Finance awareness

JP Morgan:
- Java
- Backend
- Databases

Flipkart:
- Scalability
- DSA

Swiggy:
- Backend
- APIs

Zomato:
- Product engineering
- Databases

Paytm:
- Payments
- Security
- Backend

Razorpay:
- APIs
- Backend
- Payment systems

Rules:

- Generate exactly ONE interview question.
- Make it realistic.
- Personalize it according to both the role and company.
- Ask only one question.
- Do NOT give the answer.
- Do NOT number the question.
- Keep it below 40 words.

Return ONLY the question.

No markdown.
No explanation.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text.strip()


def review_interview_answer(role, company, difficulty, category, question, answer):

    prompt = f"""
You are a senior interviewer from {company}.

Evaluate the answer exactly like an interviewer from {company} would.

Consider the company's interview expectations while scoring.
Candidate Role:
{role}

Target Company:
{company} 

Difficulty:
{difficulty}

Interview Category:
{category}

Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer professionally.

Return ONLY valid JSON.

{{
    "score": 8,
    "strengths": [
        "",
        "",
        ""
    ],
    "improvements": [
        "",
        "",
        ""
    ],
    "communication": 8,
    "technical": 9,
    "confidence": 8,
    "improved_answer": "",
    "overall_feedback": ""
}}

Rules:

- score must be out of 10
- communication out of 10
- technical out of 10
- confidence out of 10
- improved_answer should be much better than user's answer
- overall_feedback should be 2-3 sentences

Return JSON only.

No markdown.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    return json.loads(text)