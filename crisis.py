# routes/crisis.py
from fastapi import APIRouter
from tasks import post_crisis_followup

router = APIRouter(prefix="/crisis", tags=["Crisis"])

@router.post("/alert")
def crisis_alert(user_id: int, location: str):
    post_crisis_followup.apply_async((user_id, 24), countdown=24*3600)
    post_crisis_followup.apply_async((user_id, 72), countdown=72*3600)
    post_crisis_followup.apply_async((user_id, 168), countdown=168*3600)
    return {"message": "Crisis alert triggered, follow-ups scheduled"}
