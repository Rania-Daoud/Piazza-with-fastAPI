from DB.database import Base
from sqlalchemy import Column, PickleType, String, Integer, TIMESTAMP, ARRAY


def is_Y_subset_of_x(x: set, y: set):
    print("invoked")
    return x.__contains__(y)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email_address = Column(String, nullable=False, unique=True)
    name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    author = Column(String, nullable=False)
    title = Column(String, nullable=False)
    message = Column(String, nullable=False)
    topics = Column(PickleType(comparator=is_Y_subset_of_x), nullable=False)
    creation_timestamp = Column(TIMESTAMP, nullable=False)
    expiry_timestamp = Column(TIMESTAMP, nullable=False)
    status = Column(String, nullable=False)


class Comments(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String, nullable=False)
    post_id = Column(Integer, nullable=False)
    author = Column(String, nullable=False)
    creation_timestamp = Column(TIMESTAMP, nullable=False)


class reactions(Base):
    __tablename__ = "reactions"

    id = Column(Integer, primary_key=True, index=True)
    user = Column(String, nullable=False)
    post_id = Column(Integer, nullable=False)
    type = Column(String, nullable=False)
