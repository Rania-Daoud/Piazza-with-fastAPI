from DB import models
from datetime import datetime
from DB.database import get_db
from sqlalchemy.orm import Session
from utils.post import CommentCreate
from APIs.posts.fetch_one import get_post
from Authentication.JWT import get_current_user
from fastapi import Depends, APIRouter, HTTPException

router = APIRouter()


@router.post("/{post_id}/comments", status_code=201)
def react(
    post_id: int,
    current_user: models.User = Depends(get_current_user),
    comment: CommentCreate = None,
    db: Session = Depends(get_db),
):
    comment_model = models.Comments(
        author=current_user.email_address,
        post_id=post_id,
        creation_timestamp=datetime.now(),
        content=comment.content,
    )
    try:
        post = get_post(post_id, current_user, db)
        if not post:
            raise HTTPException(status_code=404, detail="Error: Post not found")
        if datetime.now() > post["expiry_timestamp"]:
            raise HTTPException(
                status_code=409,
                detail="Error: This post expired, you can no longer comment",
            )
        db.add(comment_model)
        db.commit()
        db.refresh(comment_model)
        return comment_model
    except HTTPException as e:
        db.rollback()
        raise HTTPException(status_code=e.status_code, detail=f"Failure: {e}")
    finally:
        db.close()
