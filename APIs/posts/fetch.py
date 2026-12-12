from DB import models
from DB.database import SessionLocal
from fastapi import Depends, APIRouter
from Authentication.JWT import get_current_user

router = APIRouter()


@router.get("/", status_code=200)
def getposts(
    current_user: models.User = Depends(get_current_user),
):
    db = SessionLocal()
    try:
        posts = db.query(models.Post).all()
        return posts
    finally:
        db.close()
