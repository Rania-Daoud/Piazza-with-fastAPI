from DB.database import Base
from sqlalchemy import Column, String, Integer, ARRAY, TIMESTAMP


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email_address = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    author = Column(String, nullable=False)
    title = Column(String, nullable=False)
    message = Column(String, nullable=False)
    topics = Column(ARRAY, nullable=False)
    comments = Column(ARRAY, nullable=False)
    creation_timestamp = Column(TIMESTAMP, nullable=False)
    expiry_timestamp = Column(TIMESTAMP, nullable=False)
    status = Column(String, nullable=False)
    likes = Column(Integer, index=True)
    dislikes = Column(Integer, index=True)
