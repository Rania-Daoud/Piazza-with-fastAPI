from DB import models
from datetime import datetime
from sqlalchemy import update
from DB.database import get_db
from sqlalchemy.orm import Session
from utils.post import ReactionCreate
from APIs.posts.fetch_one import get_post
from Authentication.JWT import get_current_user
from fastapi import Depends, APIRouter, HTTPException

router = APIRouter()


@router.put("/{post_id}/reaction", status_code=200)
def react(
    post_id: int,
    current_user: models.User = Depends(get_current_user),
    reaction: ReactionCreate = None,
    db: Session = Depends(get_db),
):
    react_model = models.reactions(
        user=current_user.email_address,
        post_id=post_id,
        type=reaction.type,
    )
    try:
        post = get_post(post_id, current_user, db)
        if not post:
            raise HTTPException(status_code=404, detail="Error: Post not found")
        if datetime.now() > post["expiry_timestamp"]:
            raise HTTPException(
                status_code=409,
                detail="Error: This post expired, you can no longer react",
            )
        if post["author"] == current_user.email_address:
            raise HTTPException(
                status_code=403,
                detail="Error: Users can't react to their own posts",
            )

        duplicate_reaction = (
            db.query(models.reactions)
            .filter(
                models.reactions.post_id == post_id,
                models.reactions.user == current_user.email_address,
            )
            .first()
        )

        if duplicate_reaction:
            statement = (
                update(models.reactions)
                .where(models.reactions.id == duplicate_reaction.id)
                .values(type=reaction.type)
            )
            db.execute(statement)
            db.commit()
        else:
            db.add(react_model)
            db.commit()
            db.refresh(react_model)
        return react_model
    except HTTPException as e:
        db.rollback()
        raise HTTPException(status_code=e.status_code, detail=f"Failure: {e}")
    finally:
        db.close()
