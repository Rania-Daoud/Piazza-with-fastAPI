from sqlalchemy.orm import Session

from DB import models
from DB.database import get_db
from fastapi import Depends, APIRouter
from Authentication.JWT import get_current_user

router = APIRouter()


@router.get("/", status_code=200)
def getposts(
    current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)
):
    try:
        posts = db.query(models.Post).all()
        return posts
    finally:
        db.close()
