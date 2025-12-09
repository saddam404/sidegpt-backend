from fastapi import APIRouter
import datetime

router = APIRouter(prefix="/api")

@router.get("/health")
def health_check():
    return {"status": "OK"}

@router.get("/ping")
def ping():
    return {"message": "pong"}

@router.get("/readiness")
def readiness():
    return {
        "status": "ready",
        "time": str(datetime.datetime.now())
    }
