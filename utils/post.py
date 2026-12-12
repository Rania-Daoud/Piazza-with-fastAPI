from datetime import datetime
from pydantic import Field, BaseModel


class PostCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    message: str = Field(min_length=3, max_length=100)
    topics: str
    expiry_timestamp: datetime


class ReactionCreate(BaseModel):
    type: str = "LIKE" or "DISLIKE"


class CommentCreate(BaseModel):
    content: str


class FullPost(BaseModel):
    id: int
    author: str
    title: str = Field(min_length=3, max_length=50)
    message: str = Field(min_length=3, max_length=100)
    topics: str
    creation_timestamp: datetime
    expiry_timestamp: datetime
    status: str = "Active" or "Archived"
    reactions_count: int
