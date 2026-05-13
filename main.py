from fastapi import FastAPI, File, UploadFile, Depends, HTTPException, Header
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from google.genai import types
from google import genai
from google.oauth2 import id_token
from google.auth.transport import requests
import json
from dotenv import load_dotenv
import os
# 1. Load the secrets from the .env file
load_dotenv()

app = FastAPI()

# 2. Use the secrets in your variables
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# The Gemini client will automatically find the GEMINI_API_KEY from the environment
client = genai.Client()

# 1. Our Database Array
receipts_db = []

class Receipt(BaseModel):
    merchantName: str
    date: str
    totalAmount: str
    currency: str

# 2. Security Function to Verify Google Users
def get_current_user(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Not logged in")
    token = authorization.split(" ")[1]
    try:
        idinfo = id_token.verify_oauth2_token(token, requests.Request(), GOOGLE_CLIENT_ID)
        return idinfo['email']
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid token")

# 3. AI Extraction Endpoint
@app.post("/extract")
async def extract_receipt(receipt: UploadFile = File(...)):
    image_bytes = await receipt.read()
    prompt = """
    Analyze this receipt and extract the following: merchantName, date, totalAmount, currency. 
    Return ONLY a valid JSON object. Do not include markdown formatting like ```json.
    """
    try:
        response = client.models.generate_content(model='gemini-2.5-flash',
            contents=[prompt, types.Part.from_bytes(data=image_bytes,mime_type=receipt.content_type)
            ]
        )
        # Clean up the text just in case Gemini includes markdown fences
        cleaned_text = response.text.replace("```json", "").replace("```", "").strip()
        return json.loads(cleaned_text)
    except Exception as e:
        return {"error": str(e)}

# 4. Save Endpoint
@app.post("/save")
async def save_receipt(receipt: Receipt, user_email: str = Depends(get_current_user)):
    receipt_record = {"user_email": user_email, "data": receipt.model_dump()}
    receipts_db.append(receipt_record)
    user_count = sum(1 for r in receipts_db if r["user_email"] == user_email)
    return {"message": "Saved successfully!", "total_receipts": user_count}

# 5. History Endpoint
@app.get("/history")
async def get_history(user_email: str = Depends(get_current_user)):
    # This adds an "id" based on the list position
    user_receipts = []
    for index, r in enumerate(receipts_db):
        if r["user_email"] == user_email:
            receipt_with_id = r["data"].copy()
            receipt_with_id["id"] = index + 1
            user_receipts.append(receipt_with_id)
    return user_receipts

# 6. Serve the Frontend UI
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    return FileResponse('static/index.html')