from sqlite3 import IntegrityError
from fastapi import APIRouter, HTTPException
from Authentication.hash import hash_password
from DB import models
from DB.database import SessionLocal
from utils import user

router = APIRouter()


@router.post("/register")
def register(user: user.UserRegister):
    user_model = models.User(
        name=user.name,
        email_address=user.email_address,
        hashed_password=hash_password(user.password),
    )
    db = SessionLocal()
    try:
        db.add(user_model)
        db.commit()
        db.refresh(user_model)
        return user_model
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Course code already exists")
    finally:
        db.close()
