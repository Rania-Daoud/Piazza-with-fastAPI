import urllib

from sqlalchemy import column, text

from DB import models
from DB.database import get_db
from sqlalchemy.orm import Session
from fastapi import Depends, APIRouter
from Authentication.JWT import get_current_user
from utils.post import FullPost, get_comments, get_reactions_count

router = APIRouter()


@router.get("/", status_code=200)
def getposts(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
    topic: str = None,
    status: str = None,
):
    try:
        # first make sure status is updated so we would de-activate inactive posts
        db.execute(
            text(
                "UPDATE posts SET status = 'INACTIVE' WHERE expiry_timestamp<CURRENT_TIMESTAMP"
            )
        )

        posts_query = db.query(models.Post)

        if status:
            posts_query = posts_query.filter(models.Post.status == status)

        posts = posts_query.all()

        if topic:
            posts = filter(lambda x: topic in list(x.topics), posts)

        full_posts: list[FullPost] = []
        for post in posts:
            comments = get_comments(post, db)
            likes_cnt, dislikes_cnt = get_reactions_count(post, db)
            fullpost: FullPost = dict(
                post.__dict__, likes=likes_cnt, dislikes=dislikes_cnt, comments=comments
            )
            full_posts.append(fullpost)
        return full_posts
    finally:
        db.close()
