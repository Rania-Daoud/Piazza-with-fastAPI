from DB import models
from DB.database import get_db
from sqlalchemy.orm import Session
from fastapi import Depends, APIRouter
from Authentication.JWT import get_current_user
from utils.post import FullPost, get_comments, get_reactions_count

router = APIRouter()


@router.get("/", status_code=200)
def getposts(
    current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)
):
    try:
        posts = db.query(models.Post).all()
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
