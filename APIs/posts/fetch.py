from DB import models
from utils import user
from fastapi import APIRouter
from DB.database import SessionLocal
from Authentication.hash import verify_password
from Authentication.JWT import create_access_token

router = APIRouter()


@router.get("/")
def getposts():
    db = SessionLocal()
    try:
        posts = db.query(models.Post).all()
        return posts
    finally:
        db.close()
