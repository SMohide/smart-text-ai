import pdfplumber
import docx
import requests
from ratelimit import limits, sleep_and_retry
from dotenv import load_dotenv
import os
<<<<<<< HEAD
import json

# Load environment variables
=======

>>>>>>> 1e942ce3352a269e93c9f9f55bf847e9005b932c
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

<<<<<<< HEAD
# Debugging: Check if API key is loaded
if not API_KEY:
    print("⚠️ WARNING: API Key is missing! Ensure GEMINI_API_KEY is set in the .env file.")

@sleep_and_retry
@limits(calls=5, period=60)  # Rate limiting
def call_api(data):
    response = requests.post(API_URL, json=data)
    
    try:
        json_response = response.json()
        print("🔹 Full API Response:", json.dumps(json_response, indent=4))  # Pretty print response
        
        # Save API response for deeper debugging
        with open("api_response_debug.json", "w", encoding="utf-8") as f:
            json.dump(json_response, f, indent=4)

        # Check if response contains expected structure
        if "candidates" in json_response and json_response["candidates"]:
            content = json_response["candidates"][0].get("content", {})
            if "parts" in content and content["parts"]:
                return content["parts"][0].get("text", "⚠️ Summarization failed.")
        
        return "⚠️ API did not return a valid summary. Check `api_response_debug.json`."
    except Exception as e:
        return f"⚠️ API error: {str(e)}"
=======
@sleep_and_retry
@limits(calls=5, period=60)  
def call_api(data):
    response = requests.post(API_URL, json=data)
    return response.json().get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "Summarization failed.")
>>>>>>> 1e942ce3352a269e93c9f9f55bf847e9005b932c

# Extract text from PDF
def extract_text_from_pdf(uploaded_file):
    with pdfplumber.open(uploaded_file) as pdf:
<<<<<<< HEAD
        extracted_text = [page.extract_text() or "" for page in pdf.pages]
        print("📄 Extracted Text from PDF:", extracted_text)  # Debugging
        return extracted_text
=======
        return [page.extract_text() or "" for page in pdf.pages]
>>>>>>> 1e942ce3352a269e93c9f9f55bf847e9005b932c

# Extract text from DOCX
def extract_text_from_docx(uploaded_file):
    doc = docx.Document(uploaded_file)
<<<<<<< HEAD
    extracted_text = ["\n".join([para.text for para in doc.paragraphs])]
    print("📄 Extracted Text from DOCX:", extracted_text)  # Debugging
    return extracted_text
=======
    return ["\n".join([para.text for para in doc.paragraphs])]
>>>>>>> 1e942ce3352a269e93c9f9f55bf847e9005b932c

# Summarize text using Gemini API
def summarize_text(text):
    if not text.strip():
<<<<<<< HEAD
        return "⚠️ No text found to summarize."
    
    # Debugging: Log the text being sent
    print("✉️ Text Sent to API:", text)
=======
        return "No text found to summarize."
>>>>>>> 1e942ce3352a269e93c9f9f55bf847e9005b932c
    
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
<<<<<<< HEAD
            return "⚠️ Unsupported file format!"

        return "\n".join([summarize_text(page) for page in extracted_text if page.strip()])
    except Exception as e:
        return f"❌ Error processing file: {str(e)}"
=======
            return "Unsupported file format!"

        return "\n".join([summarize_text(page) for page in extracted_text if page.strip()])
    except Exception as e:
        return f"Error processing file: {str(e)}"
>>>>>>> 1e942ce3352a269e93c9f9f55bf847e9005b932c
