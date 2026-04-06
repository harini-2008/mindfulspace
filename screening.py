from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import ScreeningResult
from database import get_db
from models_db import ScreeningDB

router = APIRouter(prefix="/screening", tags=["Screening"])

@router.post("/")
def submit_screening(result: ScreeningResult, db: Session = Depends(get_db)):
    screening = ScreeningDB(**result.dict())
    db.add(screening)
    db.commit()
    db.refresh(screening)
    return {"id": screening.id, "risk": screening.risk_level}
