from DB import models
from sqlalchemy import or_, text
from datetime import datetime
from DB.database import get_db
from utils.post import PostWithReactins
from sqlalchemy.orm import Session
from fastapi import Depends, APIRouter
from Authentication.JWT import get_current_user

router = APIRouter()


@router.get("/{topic}", status_code=200)
def get_most_active(
    topic: str,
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

        posts = db.query(models.Post).filter(
            models.Post.expiry_timestamp > datetime.now()
        )
        posts = filter(lambda x: topic in list(x.topics), posts)
        top_post: PostWithReactins = {}

        for post in posts:
            reaction = (
                db.query(models.reactions)
                .filter(models.reactions.post_id == post.id)
                .count()
            )
            if not top_post:
                top_post = dict(post.__dict__, reactions_count=reaction)
            elif reaction > top_post["reactions_count"]:
                top_post = dict(post.__dict__, reactions_count=reaction)
            elif (
                reaction == top_post["reactions_count"]
                and post.creation_timestamp > top_post.creation_timestamp
            ):
                top_post = dict(post.__dict__, reactions_count=reaction)
            elif (
                reaction == top_post["reactions_count"]
                and post.creation_timestamp == top_post.creation_timestamp
                and post.id < top_post.id
            ):
                top_post = dict(post.__dict__, reactions_count=reaction)
        return top_post

    finally:
        db.close()
