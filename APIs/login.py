from fastapi import APIRouter
import json
from utils import user


router = APIRouter()


@router.post("/login")
def register_preview(user: user.UserRegister):
    found = False
    with open('DB/users.json', 'r') as f:
        data = json.load(f)
        user = {"name": user.name, "email": user.email,
                "password": user.password}
        for registered_user in data:
            print(registered_user)
            print(user)
            if user == registered_user:
                found = True
                break
    return {"found": found}
