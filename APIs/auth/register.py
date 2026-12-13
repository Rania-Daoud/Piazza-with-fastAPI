from DB import models
from utils import user
from DB.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from Authentication.hash import hash_password
from fastapi import Depends, APIRouter, HTTPException

router = APIRouter()


@router.post("/register", status_code=201)
def register(user: user.UserRegister, db: Session = Depends(get_db)):
    user_model = models.User(
        name=user.name,
        email_address=user.email_address,
        hashed_password=hash_password(user.password),
    )

    try:
        db.add(user_model)
        db.commit()
        db.refresh(user_model)
        return user_model
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Conflict: user already exists")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failure: {e}")
    finally:
        db.close()
