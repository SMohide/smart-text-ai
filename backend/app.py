import streamlit as st
import requests
from services.home import home_page  

st.set_page_config(page_title="AI Document Processor", layout="wide")

API_URL = "http://127.0.0.1:8000"

st.sidebar.title("🔍 Features")
selected_function = st.sidebar.radio(
    "Select Functionality:",
    ["🏠 Home", "📂 Extract Text", "📑 Summarize Text", "🌎 Translate Text", "🔠 Transliteration", "🖼️ Extract Images", "❓ Q&A"]
)

# Load Home Page
if selected_function == "🏠 Home":
    home_page()

# File upload helper function
def upload_file_and_post(endpoint: str, file):
    files = {"file": (file.name, file.getvalue(), file.type)}
    response = requests.post(f"{API_URL}/{endpoint}", files=files)
    return response

# Summarize Text
if selected_function == "📑 Summarize Text":
    st.title("Summarize Text from Documents")
    uploaded_file = st.file_uploader("Upload a PDF or DOCX", type=["pdf", "docx"])

    if uploaded_file:
        response = upload_file_and_post("summarize-text", uploaded_file)
        if response.status_code == 200:
            st.text_area("Summary:", response.json().get("summary", "Summarization failed!"), height=300)
        else:
            st.error(f"Failed to summarize text! Error: {response.text}")

# Extract Text
if selected_function == "📂 Extract Text":
    st.title("Extract Text from Documents")
    uploaded_file = st.file_uploader("Upload a PDF or DOCX", type=["pdf", "docx"])

    if uploaded_file:
        response = upload_file_and_post("extract-text", uploaded_file)
        if response.status_code == 200:
            st.text_area("Extracted Text:", response.json().get("extracted_text", ""), height=300)
        else:
            st.error("Failed to extract text!")
