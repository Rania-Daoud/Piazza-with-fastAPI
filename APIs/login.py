from DB import models
from utils import user
from fastapi import APIRouter
from DB.database import SessionLocal
from Authentication.hash import verify_password
from Authentication.JWT import create_access_token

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
            if verified_password:
                token = create_access_token({"sub": user.email_address})
                return {"access_token": token, "token_type": "bearer"}
        return {"found": False}
    finally:
        db.close()
