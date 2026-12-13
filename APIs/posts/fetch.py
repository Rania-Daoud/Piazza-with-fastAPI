from DB import models
from DB.database import get_db
from sqlalchemy.orm import Session
from fastapi import Depends, APIRouter
from Authentication.JWT import get_current_user
from utils.post import FullPost

router = APIRouter()


def get_comments(post: models.Post, db: Session):
    comments = (
        db.query(models.Comments).filter(models.Comments.post_id == post.id).all()
    )
    return comments


def get_reactions_count(post: models.Post, db: Session):
    likes = (
        db.query(models.reactions)
        .filter(models.reactions.post_id == post.id)
        .filter(models.reactions.type == "LIKE")
        .count()
    )

    dislikes = (
        db.query(models.reactions)
        .filter(models.reactions.post_id == post.id)
        .filter(models.reactions.type == "DISLIKE")
        .count()
    )
    return likes, dislikes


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
