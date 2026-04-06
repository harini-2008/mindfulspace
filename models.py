from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    id: int
    name: str
    email: str
    role: str

class ScreeningResult(BaseModel):
    user_id: int
    phq9_score: int
    gad7_score: int
    risk_level: str

class Appointment(BaseModel):
    id: int
    user_id: int
    counselor_id: int
    datetime: str
    anonymous: bool = True

class MoodEntry(BaseModel):
    user_id: int
    mood: str
    timestamp: str
    notes: Optional[str] = None

class ForumPost(BaseModel):
    user_id: int
    content: str
    voice_note: bool = False
