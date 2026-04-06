from fastapi import APIRouter

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/")
def admin_dashboard():
    # Query DB for stress trends, heatmaps
    return {"stress_trends": "live data", "heatmap": "generated"}
