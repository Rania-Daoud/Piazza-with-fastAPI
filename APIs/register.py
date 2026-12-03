from fastapi import APIRouter
import json
from utils import user


router = APIRouter()


@router.post("/register")
def register_preview(user: user.UserRegister):
    data = [{
        "name": user.name,
        "email": user.email,
        "password": user.password
            }]
    with open('DB/users.json', 'r') as f:
        data = json.load(f)
        data.append({
            "name": user.name,
            "email": user.email,
            "password": user.password
        })
    with open('DB/users.json', 'w') as f:
        json.dump(data, f)

    return {
        "username": user.name,
        "email": user.email,
        "message": "Validation passed"
    }
