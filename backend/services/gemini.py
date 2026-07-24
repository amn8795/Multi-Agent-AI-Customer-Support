import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_gemini(prompt, history=[]):
    context = ""

    for item in history:
        context += f"{item['role']}: {item['message']}\n"

    final_prompt = context + f"\nUser: {prompt}"

    response = model.generate_content(final_prompt)

    return response.text