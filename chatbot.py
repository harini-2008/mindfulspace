# routes/chatbot.py
from fastapi import APIRouter
import azure.cognitiveservices.speech as speechsdk

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])

@router.post("/voice")
def chatbot_voice():
    speech_config = speechsdk.SpeechConfig(subscription="YOUR_KEY", region="YOUR_REGION")
    audio_config = speechsdk.AudioConfig(use_default_microphone=True)
    recognizer = speechsdk.SpeechRecognizer(speech_config, audio_config)

    print("Speak now...")
    result = recognizer.recognize_once()
    return {"voice_input": result.text, "reply": f"AI coping strategy for: {result.text}"}
