from DB import models
from DB.database import SessionLocal
from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.get("/{post_id}", status_code=200)
def get_post(post_id: int):
    db = SessionLocal()
    try:
        post = db.query(models.Post).filter(models.Post.id == post_id).first()
        if post is None:
            raise HTTPException(status_code=404, detail="post not found")
        return post
    finally:
        db.close()
