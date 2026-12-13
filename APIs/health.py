from fastapi import APIRouter

router = APIRouter()


@router.get("/", status_code=200)
def home():
    return {"message": "Hello world from the home router!"}
