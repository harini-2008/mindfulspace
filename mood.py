from fastapi import APIRouter, Depends, WebSocket
from sqlalchemy.orm import Session
from models import MoodEntry
from database import get_db, SessionLocal
from models_db import MoodDB

router = APIRouter(prefix="/mood", tags=["Mood"])

@router.post("/")
def log_mood(entry: MoodEntry, db: Session = Depends(get_db)):
    mood = MoodDB(**entry.dict())
    db.add(mood)
    db.commit()
    db.refresh(mood)
    return {"id": mood.id, "mood": mood.mood}

@router.websocket("/ws")
async def mood_ws(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_json()
        db = SessionLocal()
        mood = MoodDB(**data)
        db.add(mood)
        db.commit()
        db.close()
        await websocket.send_json({"status": "Mood logged", "mood": mood.mood})
from fastapi import APIRouter, Depends, WebSocket
from sqlalchemy.orm import Session
from models import MoodEntry
from database import get_db, SessionLocal
from models_db import MoodDB

router = APIRouter(prefix="/mood", tags=["Mood"])

@router.post("/")
def log_mood(entry: MoodEntry, db: Session = Depends(get_db)):
    mood = MoodDB(**entry.dict())
    db.add(mood)
    db.commit()
    db.refresh(mood)
    return {"id": mood.id, "mood": mood.mood}

@router.websocket("/ws")
async def mood_ws(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_json()
        db = SessionLocal()
        mood = MoodDB(**data)
        db.add(mood)
        db.commit()
        db.close()
        await websocket.send_json({"status": "Mood logged", "mood": mood.mood})
