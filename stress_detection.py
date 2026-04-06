# routes/stress_detection.py
from fastapi import APIRouter
import cv2, numpy as np
import mediapipe as mp
import heartpy as hp

router = APIRouter(prefix="/stress", tags=["StressDetection"])

@router.get("/scan")
def scan_stress():
    cap = cv2.VideoCapture(0)  # 0 = default webcam
    mp_face = mp.solutions.face_detection.FaceDetection(min_detection_confidence=0.5)

    heart_rates = []
    for _ in range(100):  # capture ~100 frames
        ret, frame = cap.read()
        if not ret:
            break
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = mp_face.process(rgb)
        if results.detections:
            # TODO: extract ROI, run rPPG algorithm
            heart_rates.append(75)  # placeholder

    cap.release()
    avg_hr = np.mean(heart_rates)
    stress_level = "high" if avg_hr > 90 else "moderate"
    return {"heart_rate": avg_hr, "stress_level": stress_level}
