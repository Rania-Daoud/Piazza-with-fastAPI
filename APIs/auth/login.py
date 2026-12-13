from sqlalchemy.orm import Session

from DB import models
from DB.database import get_db
from utils import user
from fastapi import APIRouter, HTTPException, Depends
from Authentication.hash import verify_password
from Authentication.JWT import create_access_token

router = APIRouter()


@router.post("/login", status_code=200)
def login(user: user.UserRegister, db: Session = Depends(get_db)):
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
        raise HTTPException(
            status_code=401,
            detail="Wrong user id or password, please try again",
        )
    finally:
        db.close()
