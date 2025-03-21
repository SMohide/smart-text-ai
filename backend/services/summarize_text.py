import pdfplumber
import docx
import requests
from ratelimit import limits, sleep_and_retry
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

# Debugging: Check if API key is loaded
if not API_KEY:
    print("⚠ WARNING: API Key is missing! Ensure GEMINI_API_KEY is set in the .env file.")

@sleep_and_retry
@limits(calls=5, period=60)  # Rate limiting
def call_api(data):
    response = requests.post(API_URL, json=data)
    
    try:
        json_response = response.json()
        # Print and return the summary directly
        if "candidates" in json_response and json_response["candidates"]:
            content = json_response["candidates"][0].get("content", {})
            if "parts" in content and content["parts"]:
                # Extract and return the summarized text
                summary_text = content["parts"][0].get("text", "⚠ Summarization failed.")
                print("📑 Summarized Text:", summary_text)  # Debugging: Directly show the summary
                return summary_text
        
        return "⚠ API did not return a valid summary."
    except Exception as e:
        return f"⚠ API error: {str(e)}"

# Extract text from PDF
def extract_text_from_pdf(uploaded_file):
    with pdfplumber.open(uploaded_file) as pdf:
        extracted_text = [page.extract_text() or "" for page in pdf.pages]
        print("📄 Extracted Text from PDF:", extracted_text)  # Debugging
        return extracted_text

# Extract text from DOCX
def extract_text_from_docx(uploaded_file):
    doc = docx.Document(uploaded_file)
    extracted_text = ["\n".join([para.text for para in doc.paragraphs])]
    print("📄 Extracted Text from DOCX:", extracted_text)  # Debugging
    return extracted_text

# Summarize text using Gemini API
def summarize_text(text):
    if not text.strip():
        return "⚠ No text found to summarize."
    
    # Debugging: Log the text being sent
    print("✉ Text Sent to API:", text)
    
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
            return "⚠ Unsupported file format!"

        # Return the summary of all pages combined (or per page depending on structure)
        summarized_text = "\n".join([summarize_text(page) for page in extracted_text if page.strip()])
        return summarized_text
    
    except Exception as e:
        return f"❌ Error processing file: {str(e)}"
