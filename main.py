from fastapi import FastAPI
from DB import models, database
from APIs import home, login, register
from APIs.posts import comment, fetch, react, create, fetch_one

models.Base.metadata.create_all(bind=database.engine)
app = FastAPI()

app.include_router(home.router, prefix="/health")
app.include_router(register.router, prefix="/auth")
app.include_router(login.router, prefix="/auth")
app.include_router(create.router, prefix="/posts")
app.include_router(fetch.router, prefix="/posts")
app.include_router(fetch_one.router, prefix="/posts")
app.include_router(react.router, prefix="/posts")
app.include_router(comment.router, prefix="/posts")
