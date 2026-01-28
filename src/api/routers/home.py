from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from src.db.session import get_db

router = APIRouter(tags=["home"])


@router.get("/", status_code=status.HTTP_200_OK)
def homepage():
    return {"message": "Welcome to the Book Friend API", "status": "running"}


@router.get("/health/live", status_code=status.HTTP_200_OK)
def liveness():
    return {"status": "alive"}


@router.get("/health/ready", status_code=status.HTTP_200_OK)
def readiness(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ready", "database": "connected"}
    except Exception as e:
        return {"status": "not_ready", "database": f"error: {str(e)}"}
