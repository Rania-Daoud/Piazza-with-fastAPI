from typing import Literal
from datetime import datetime
from pydantic import Field, BaseModel
from sqlalchemy.orm import Session

from DB import models


class PostCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    message: str = Field(min_length=3, max_length=100)
    topics: set
    expiry_timestamp: datetime


class ReactionCreate(BaseModel):
    type: Literal["LIKE", "DISLIKE"]


class CommentCreate(BaseModel):
    content: str


class PostWithReactins(BaseModel):
    id: int
    author: str
    title: str = Field(min_length=3, max_length=50)
    message: str = Field(min_length=3, max_length=100)
    topics: str
    creation_timestamp: datetime
    expiry_timestamp: datetime
    status: Literal["Active", "Archived"]
    reactions_count: int
    comments: list


class FullPost(BaseModel):
    id: int
    author: str
    title: str = Field(min_length=3, max_length=50)
    message: str = Field(min_length=3, max_length=100)
    topics: str
    creation_timestamp: datetime
    expiry_timestamp: datetime
    status: Literal["Active", "Archived"]
    likes: int
    dislikes: int
    comments: list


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
