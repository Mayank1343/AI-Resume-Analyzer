import json
from google import genai
from config import Config

client = genai.Client(api_key=Config.GEMINI_API_KEY)


def analyze_resume_with_openai(resume_text: str, job_description: str) -> dict:
    if not Config.GEMINI_API_KEY:
        raise RuntimeError("Gemini API key is missing.")

    prompt = f"""
You are an experienced ATS recruiter and HR manager.

Compare the following resume with the job description.

Return ONLY valid JSON.

Format:

{{
  "ats_score": 85,
  "strengths": [],
  "weaknesses": [],
  "missing_keywords": [],
  "suggestions": [],
  "overall_feedback": ""
}}

Rules:
- ATS score between 0 and 100
- Exactly 5 strengths
- Exactly 5 weaknesses
- Exactly 10 missing_keywords
- Exactly 5 suggestions
- overall_feedback around 150 words
- Do NOT return markdown
- Do NOT wrap JSON in ``` blocks

Resume:

{resume_text}

Job Description:

{job_description}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    text = response.text

    if not text:
        raise RuntimeError("Gemini returned an empty response.")

    return json.loads(text)