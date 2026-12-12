from DB import models
from datetime import datetime
from sqlite3 import IntegrityError
from utils.post import CommentCreate
from DB.database import SessionLocal
from Authentication.JWT import get_current_user
from fastapi import Depends, APIRouter, HTTPException

router = APIRouter()


@router.post("/{post_id}/comments")
def react(
    post_id: int,
    current_user: models.User = Depends(get_current_user),
    comment: CommentCreate = None,
):
    comment_model = models.Comments(
        author=current_user.email_address,
        post_id=post_id,
        creation_timestamp=datetime.now(),
        content=comment.content,
    )
    db = SessionLocal()
    try:
        db.add(comment_model)
        db.commit()
        db.refresh(comment_model)
        return comment_model
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failure: {e}")
    finally:
        db.close()
