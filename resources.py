# routes/resources.py
import requests
from fastapi import APIRouter

router = APIRouter(prefix="/resources", tags=["Resources"])

@router.get("/translate")
def translate_text(text: str, to_lang: str = "ta"):
    endpoint = "https://api.cognitive.microsofttranslator.com/translate"
    params = {"api-version": "3.0", "to": to_lang}
    headers = {"Ocp-Apim-Subscription-Key": "YOUR_KEY", "Content-Type": "application/json"}
    body = [{"text": text}]
    response = requests.post(endpoint, params=params, headers=headers, json=body)
    return response.json()
