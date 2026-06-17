# store/ai_utils.py

import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_description(name, category):

    prompt = f"""
Write an attractive and professional e-commerce product description.

Product Name: {name}
Category: {category}

Requirements:
- Length: 50-70 words
- Highlight key features and benefits
- Use persuasive but natural language
- Do not use bullet points
- Return only the description
"""

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception:

        return "Unable to generate description at the moment. Please try again later."