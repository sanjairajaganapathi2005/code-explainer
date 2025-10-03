# file: ui.py
import streamlit as st
import requests

API_URL = "http://localhost:8000/v1/process"

st.set_page_config(page_title="Code Explainer & Converter", layout="wide")

st.title("💡 Code Explainer & Converter (Gemini)")

st.sidebar.header("Settings")
action = st.sidebar.selectbox("Action", ["explain", "convert", "both"])
lang = st.sidebar.text_input("Source Language", "python")
target_lang = None
if action in ["convert", "both"]:
    target_lang = st.sidebar.text_input("Target Language", "javascript")

code_input = st.text_area("Paste your code here:", height=200)

if st.button("Run"):
    if not code_input.strip():
        st.warning("Please paste some code first!")
    else:
        payload = {"action": action, "code": code_input, "lang": lang, "target_lang": target_lang}
        with st.spinner("Processing with Gemini..."):
            resp = requests.post(API_URL, json=payload)
        if resp.status_code == 200:
            data = resp.json()
            if data.get("explanation"):
                st.subheader("📖 Explanation")
                st.markdown(data["explanation"])
            if data.get("converted_code"):
                st.subheader("🔄 Converted Code")
                # Extract code and summary for better display
                code_block = data["converted_code"]
                summary_block = ""
                # Look for summary section
                if "### Summary of Changes" in code_block:
                    code_parts = code_block.split("### Summary of Changes")
                    code_block = code_parts[0].strip()
                    summary_block = "### Summary of Changes" + code_parts[1]
                # Extract code from markdown
                import re
                code_match = re.search(r"```javascript([\s\S]*?)```", code_block)
                if code_match:
                    js_code = code_match.group(1).strip()
                    st.code(js_code, language="javascript")
                else:
                    st.code(code_block, language=target_lang or "text")
                # Show summary below the code box
                if summary_block:
                    st.markdown(summary_block)
            if data.get("optimization_tips"):
                st.subheader("⚡ Optimization Tips")
                st.markdown(data["optimization_tips"])
        else:
            st.error(f"Error: {resp.text}")

# Optional: Add custom CSS for better appearance
st.markdown("""
<style>
    .stMarkdown h3 { color: #0072C6; }
    .stMarkdown ul { margin-bottom: 1em; }
</style>
""", unsafe_allow_html=True)

