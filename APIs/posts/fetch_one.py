from datetime import datetime

from sqlalchemy import text

from DB import models
from DB.database import get_db
from sqlalchemy.orm import Session
from Authentication.JWT import get_current_user
from fastapi import Depends, APIRouter, HTTPException, HTTPException

from utils.post import FullPost, get_comments, get_reactions_count

router = APIRouter()


@router.get("/{post_id}", status_code=200)
def get_post(
    post_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        # first make sure status is updated so we would de-activate inactive posts
        db.execute(
            text(
                "UPDATE posts SET status = 'INACTIVE' WHERE expiry_timestamp<CURRENT_TIMESTAMP"
            )
        )
        post = db.query(models.Post).filter(models.Post.id == post_id).first()
        if post is None:
            raise HTTPException(status_code=404, detail="post not found")

        comments = get_comments(post, db)
        likes_cnt, dislikes_cnt = get_reactions_count(post, db)
        fullpost: FullPost = dict(
            post.__dict__, likes=likes_cnt, dislikes=dislikes_cnt, comments=comments
        )

        return fullpost
    finally:
        db.close()
