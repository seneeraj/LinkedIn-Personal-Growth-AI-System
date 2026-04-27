import pdfplumber
from openai import OpenAI
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# ---------------- PDF ----------------
def extract_text_from_pdf(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


# ---------------- OPENAI ----------------
def ask_openai(prompt, api_key=None, model="gpt-4o-mini"):
    client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content


# ---------------- LOCAL LLM (OLLAMA) ----------------
def ask_local_llm(prompt, model="llama3"):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            }
        )
        return response.json()["response"]
    except Exception as e:
        return f"❌ Local LLM Error: {str(e)}"


# ---------------- ROUTER ----------------
def ask_ai(prompt, mode, api_key=None, model="gpt-4o-mini"):
    try:
        if mode == "Local LLM (Free)":
            return ask_local_llm(prompt)

        elif mode == "User API Key":
            return ask_openai(prompt, api_key, model)

        elif mode == "Developer Mode":
            return ask_openai(prompt, None, model)

    except Exception as e:
        return f"⚠️ AI Error: {str(e)}"