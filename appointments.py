from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import Appointment
from database import get_db
from models_db import AppointmentDB

router = APIRouter(prefix="/appointments", tags=["Appointments"])

@router.post("/")
def book_appointment(appt: Appointment, db: Session = Depends(get_db)):
    appointment = AppointmentDB(**appt.dict())
    db.add(appointment)
    db.commit()
    db.refresh(appointment)
    return {"appointment_id": appointment.id}
