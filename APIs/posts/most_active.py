from datetime import datetime

from DB import models
from sqlalchemy import or_
from fastapi import APIRouter
from utils.post import FullPost
from DB.database import SessionLocal

router = APIRouter()


@router.get("/", name="sports", status_code=200)
def get_most_active(topic: str):
    db = SessionLocal()
    try:
        filter_list = [models.Post.topics.contains(topic)]

        posts = (
            db.query(models.Post)
            .filter(or_(*filter_list))
            .filter(models.Post.expiry_timestamp > datetime.now())
        )
        top_post: FullPost = {}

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
