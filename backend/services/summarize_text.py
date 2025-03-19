import pdfplumber
import docx
import requests
from ratelimit import limits, sleep_and_retry
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

@sleep_and_retry
@limits(calls=5, period=60)  
def call_api(data):
    response = requests.post(API_URL, json=data)
    return response.json().get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "Summarization failed.")

# Extract text from PDF
def extract_text_from_pdf(uploaded_file):
    with pdfplumber.open(uploaded_file) as pdf:
        return [page.extract_text() or "" for page in pdf.pages]

# Extract text from DOCX
def extract_text_from_docx(uploaded_file):
    doc = docx.Document(uploaded_file)
    return ["\n".join([para.text for para in doc.paragraphs])]

# Summarize text using Gemini API
def summarize_text(text):
    if not text.strip():
        return "No text found to summarize."
    
    data = {"contents": [{"parts": [{"text": f"Summarize this:\n{text}"}]}]}
    return call_api(data)

# Summarization process
def summarize_text_page(file):
    try:
        if file.filename.endswith(".pdf"):
            extracted_text = extract_text_from_pdf(file.file)
        elif file.filename.endswith(".docx"):
            extracted_text = extract_text_from_docx(file.file)
        else:
            return "Unsupported file format!"

        return "\n".join([summarize_text(page) for page in extracted_text if page.strip()])
    except Exception as e:
        return f"Error processing file: {str(e)}"
