from fastapi import APIRouter

router = APIRouter(prefix="/counselor", tags=["Counselor"])

@router.get("/assistant")
def counselor_ai(user_id: int):
    # AI assistant automates notes + follow-ups
    return {"message": f"Automated notes for counselor {user_id}"}
