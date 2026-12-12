from DB import models
from DB.database import SessionLocal
from Authentication.JWT import get_current_user
from fastapi import APIRouter, HTTPException, Depends, APIRouter, HTTPException

router = APIRouter()


@router.get("/{post_id}", status_code=200)
def get_post(
    post_id: int,
    current_user: models.User = Depends(get_current_user),
):
    db = SessionLocal()
    try:
        post = db.query(models.Post).filter(models.Post.id == post_id).first()
        if post is None:
            raise HTTPException(status_code=404, detail="post not found")
        return post
    finally:
        db.close()
