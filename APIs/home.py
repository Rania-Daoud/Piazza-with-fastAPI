# APIRouter lets this file define routes outside main.py.
from fastapi import APIRouter

# This router will hold all movie-related endpoints.
router = APIRouter()


# This route will become /home/ after we connect it in main.py.
@router.get("/")
def get_movies():
    return {"message": "Hello world from the home router!"}