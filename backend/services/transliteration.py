from fastapi import APIRouter, UploadFile, File, Form, HTTPException
import pdfplumber
import docx
import requests
import os
from typing import Optional
from dotenv import load_dotenv

router = APIRouter()
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

def transliterate_text(text: str, target_language: str):
    if not API_KEY:
        raise HTTPException(status_code=400, detail="API Key is missing!")
    
    prompt = f"""
    Transliterate (do not translate) the following text to {target_language} script:
    - Keep the original meaning and pronunciation
    - Only change the script to {target_language}
    - Maintain all punctuation and formatting
    
    Text: {text}
    """

    try:
        response = requests.post(
            API_URL,
            json={
                "contents": [{
                    "parts": [{"text": prompt}]
                }],
                "generationConfig": {
                    "temperature": 0.3,
                    "maxOutputTokens": 2048
                }
            }
        )
        
        response.raise_for_status()
        result = response.json()
        
        if "candidates" in result and len(result["candidates"]) > 0:
            return result["candidates"][0]["content"]["parts"][0]["text"]
        else:
            raise HTTPException(status_code=500, detail="No transliteration generated")
            
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"API request failed: {str(e)}")

@router.post("/transliterate/")
async def transliterate_endpoint(
    file: Optional[UploadFile] = File(None),
    text: Optional[str] = Form(None),
    target_script: str = Form(...),
    file_upload: bool = Form(...)
):
    try:
        if file_upload and file:
            if file.filename.endswith('.pdf'):
                with pdfplumber.open(file.file) as pdf:
                    text = "\n".join([page.extract_text() or "" for page in pdf.pages])
            elif file.filename.endswith('.docx'):
                doc = docx.Document(file.file)
                text = "\n".join([para.text for para in doc.paragraphs])
            else:
                raise HTTPException(status_code=400, detail="Unsupported file format. Only PDF and DOCX are allowed.")
        elif not text:
            raise HTTPException(status_code=400, detail="Either file or text must be provided")
        
        if not text.strip():
            raise HTTPException(status_code=400, detail="No text found to transliterate")
            
        result = transliterate_text(text, target_script)
        return {"transliterated_text": result}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
