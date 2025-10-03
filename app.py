# file: app.py
import os
import uuid
import datetime

# Minimal FastAPI backend using only functions, no classes, no security logic
import os
from fastapi import FastAPI, Request
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)
app = FastAPI()

def gemini_generate(prompt: str) -> str:
    try:
        response = genai.GenerativeModel("gemini-2.5-flash").generate_content(prompt)
        return getattr(response, "text", str(response))
    except Exception as e:
        return f"Error: {str(e)}"

@app.post("/v1/process")
async def process(request: Request):
    data = await request.json()
    action = data.get("action")
    code = data.get("code")
    lang = data.get("lang")
    target_lang = data.get("target_lang")

    explanation = converted_code = optimization_tips = None


    if action in ["explain", "both"]:
        prompt = (
            f"Explain what this {lang} code line by line with very small explanations. Focus on the main logic and purpose.\n\nCode:\n{code}"
        )
        explanation = gemini_generate(prompt)

    if action in ["convert", "both"]:
        if not target_lang:
            return {"error": "target_lang required for convert action"}
        prompt = (
            f"Convert this {lang} code to {target_lang} with very small single-line comments. Keep the logic, and summarize the changes in single sentences.\n\nCode:\n{code}"
        )
        converted_code = gemini_generate(prompt)

    opt_prompt = (
        f"Suggest 4 to 5 practical improvements for this {lang} code. Be concise and focus on clarity, efficiency, or robustness.\n\nCode:\n{code}"
    )
    optimization_tips = gemini_generate(opt_prompt)


    return {
        "explanation": explanation,
        "converted_code": converted_code,
        "optimization_tips": optimization_tips
    }
