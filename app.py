import streamlit as st
import requests
from docx import Document

# 🔑 Groq API Key
GROQ_API_KEY = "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"

# 📝 Hardcoded docx file path
file_path = "C:\\Users\\abbir\\OneDrive\\Desktop\\Empathy Tasks\\Empathy project\\BMW project\\bmw.docx"

# 📄 Extract text from file
def extract_text_from_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])

# 🤖 Send prompt + doc text to Groq
def ask_groq(prompt, text):
    full_prompt = f"{prompt}\n\nDocument Text:\n{text}"
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "llama3-70b-8192",
        "messages": [
            {"role": "system", "content": "You are a helpful legal assistant."},
            {"role": "user", "content": full_prompt}
        ],
        "temperature": 0.5
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"❌ Error: {str(e)}"

# 🎨 Streamlit UI
st.set_page_config(page_title="Ask AI on Regulatory Doc")
st.title("📄 Ask Anything from the Regulation Document")

# 🧠 Prompt input
user_prompt = st.text_area("✍️ Enter your prompt", placeholder="E.g., Summarize this document in plain language.")

# 🚀 Ask button
if st.button("🚀 Run AI on Document"):
    try:
        doc_text = extract_text_from_docx(file_path)
        with st.spinner("Talking to Groq AI..."):
            result = ask_groq(user_prompt, doc_text)
        st.subheader("📘 AI Result:")
        st.write(result)
    except FileNotFoundError:
        st.error("❌ File not found. Please check the file path in your code.")