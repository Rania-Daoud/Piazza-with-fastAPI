from sqlalchemy.orm import Session

from DB import models
from datetime import datetime
from utils.post import PostCreate
from sqlite3 import IntegrityError
from DB.database import get_db
from Authentication.JWT import get_current_user
from fastapi import Depends, APIRouter, HTTPException

router = APIRouter()


@router.post("/", status_code=201)
def create_post(
    current_user: models.User = Depends(get_current_user),
    post: PostCreate = None,
    db: Session = Depends(get_db),
):

    post_model = models.Post(
        author=current_user.email_address,
        title=post.title,
        message=post.message,
        topics=post.topics,
        creation_timestamp=datetime.now(),
        expiry_timestamp=post.expiry_timestamp,
        status="Active",
    )
    try:
        db.add(post_model)
        db.commit()
        db.refresh(post_model)
        return post_model
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409)
    finally:
        db.close()
