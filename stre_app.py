
import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai
import re

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

st.set_page_config(page_title="Code Explainer & Converter", layout="wide")
st.title("💡 Code Explainer & Converter (Gemini)")

st.sidebar.header("Settings")
action = st.sidebar.selectbox("Action", ["explain", "convert", "both"])
lang = st.sidebar.text_input("Source Language", "python")
target_lang = None
if action in ["convert", "both"]:
    target_lang = st.sidebar.text_input("Target Language", "javascript")

code_input = st.text_area("Paste your code here:", height=200)

# Helper function to call Gemini API
def gemini_generate(prompt: str) -> str:
    try:
        response = genai.GenerativeModel("gemini-2.5-flash").generate_content(prompt)
        return getattr(response, "text", str(response))
    except Exception as e:
        return f"Error: {str(e)}"

if st.button("Run"):
    if not code_input.strip():
        st.warning("Please paste some code first!")
    else:
        with st.spinner("🔄 Loading... Please wait while Gemini analyzes your code."):
            explanation = converted_code = optimization_tips = None
            if action in ["explain", "both"]:
                prompt = (
            f"Explain what this {lang} code line by line with very small explanations. Focus on the main logic and purpose.\n\nCode:\n{code_input}"
                )
                explanation = gemini_generate(prompt)
            if action in ["convert", "both"]: 
                if not target_lang:
                    st.error("Target language required for convert action.")
                else:
                    prompt = (
                        f"Convert this {lang} code to {target_lang} with very small single-line comments. Keep the logic, add comments, and summarize the changes in 2 sentences.\n\nCode:\n{code_input}"
                    )
                    converted_code = gemini_generate(prompt)
            prompt = (
                f"Suggest 3-5 practical improvements for this {lang} code. Be concise and focus on clarity, efficiency, or robustness.\n\nCode:\n{code_input}"
            )
            optimization_tips = gemini_generate(prompt)

        if explanation:
            st.subheader("📖 Explanation")
            st.markdown(explanation)
        if converted_code:
            st.subheader("🔄 Converted Code")
            code_block = converted_code
            summary_block = ""
            if "### Summary of Changes" in code_block:
                code_parts = code_block.split("### Summary of Changes")
                code_block = code_parts[0].strip()
                summary_block = "### Summary of Changes" + code_parts[1]
            code_match = re.search(r"```(\w+)?([\s\S]*?)```", code_block)
            if code_match:
                code_lang = code_match.group(1) or (target_lang or "text")
                code_content = code_match.group(2).strip()
                st.code(code_content, language=code_lang)
            else:
                st.code(code_block, language=target_lang or "text")
            if summary_block:
                st.markdown(summary_block)
        if optimization_tips:
            st.subheader("⚡ Optimization Tips")
            st.markdown(optimization_tips)

# Optional: Add custom CSS for better appearance
st.markdown("""
<style>
    .stMarkdown h3 { color: #0072C6; }
    .stMarkdown ul { margin-bottom: 1em; }
</style>
""", unsafe_allow_html=True)
