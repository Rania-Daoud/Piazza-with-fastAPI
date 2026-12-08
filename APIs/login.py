from DB import models
from utils import user
from fastapi import APIRouter
from DB.database import SessionLocal
from Authentication.hash import verify_password

router = APIRouter()


@router.post("/login")
def login(user: user.UserRegister):
    db = SessionLocal()
    try:
        matching_user = (
            db.query(models.User)
            .filter(
                models.User.name == user.name,
                models.User.email_address == user.email_address,
            )
            .first()
        )
        if matching_user:
            verified_password = verify_password(
                user.password, matching_user.hashed_password
            )
            return {"found": verified_password}
        return {"found": False}
    finally:
        db.close()
