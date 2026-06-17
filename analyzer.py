from dotenv import load_dotenv
import google.generativeai as genai
import os
import json

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def analyze_resume(text):

    prompt = f"""
You are a professional ATS (Applicant Tracking System).

Analyze the following resume.

Resume:
{text}

Return ONLY valid JSON.

JSON Format:

{{
    "ats_score": 0,
    "skills_found": [],
    "missing_keywords": [],
    "strengths": [],
    "weaknesses": [],
    "suggestions": []
}}

Rules:
1. ATS score should be between 0 and 100.
2. Extract all technical skills found in the resume.
3. Suggest important ATS keywords that are missing.
4. Mention resume strengths.
5. Mention resume weaknesses.
6. Give actionable suggestions.
7. Return ONLY JSON.
"""

    response = model.generate_content(prompt)

    result = response.text.strip()

    # Remove markdown if Gemini returns it
    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    try:
        return json.loads(result)

    except Exception as e:
        print("JSON Parsing Error:", e)
        print("Gemini Response:", result)

        return {
            "ats_score": 0,
            "skills_found": [],
            "missing_keywords": [],
            "strengths": [],
            "weaknesses": [],
            "suggestions": [
                "Unable to analyze resume"
            ]
        }