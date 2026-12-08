from fastapi import APIRouter
from DB import models
from DB.database import SessionLocal
from utils import user


router = APIRouter()


@router.post("/login")
def login(user: user.UserRegister):
    db = SessionLocal()
    try:
        matching_user = db.query(models.User).filter(
            models.User.name == user.name,
            models.User.email_address == user.email_address,
            models.User.password == user.password).first()
        if matching_user:
            return {"found": True}
        return {"found": False}
    finally:
        db.close()
