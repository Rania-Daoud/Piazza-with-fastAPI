from DB import models
from sqlite3 import IntegrityError
from DB.database import SessionLocal
from utils.post import ReactionCreate
from Authentication.JWT import get_current_user
from fastapi import Depends, APIRouter, HTTPException

router = APIRouter()


@router.put("/{post_id}/reaction")
def react(
    post_id: int,
    current_user: models.User = Depends(get_current_user),
    reaction: ReactionCreate = None,
):
    react_model = models.reactions(
        user=current_user.email_address,
        post_id=post_id,
        type=reaction.type,
    )
    db = SessionLocal()
    try:
        db.add(react_model)
        db.commit()
        db.refresh(react_model)
        return react_model
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409)
    finally:
        db.close()
