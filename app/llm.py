# app/llm.py

import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")


GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"


def ask_llm(role_prompt, user_input):
    """
    Send role prompt + user query to Gemini API
    """

    prompt = f"""
{role_prompt}

Strict Rules:
- If question is outside your role, reply ONLY: "Out of scope for my role."

User: {user_input}
"""

    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 300
        }
    }

    response = requests.post(GEMINI_URL, json=payload)

    if response.status_code != 200:
        raise RuntimeError(response.text)

    data = response.json()

    try:
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except:
        return " No valid response from Gemini"
