from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from services.summarize_text import summarize_text_page
from services.document_upload import process_document_upload
import uvicorn

app = FastAPI(title="AI Document Processor API")

# Extract text from PDF or DOCX
@app.post("/extract-text/")
async def extract_text(file: UploadFile = File(...)):
    try:
        extracted_text = process_document_upload(file)
        return JSONResponse(content={"extracted_text": extracted_text})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Summarize text
@app.post("/summarize-text/")
async def summarize_text(file: UploadFile = File(...)):
    try:
        summary = summarize_text_page(file)
        return JSONResponse(content={"summary": summary})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
