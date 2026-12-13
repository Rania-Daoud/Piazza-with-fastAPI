from typing import Literal
from datetime import datetime
from pydantic import Field, BaseModel


class PostCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    message: str = Field(min_length=3, max_length=100)
    topics: str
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
