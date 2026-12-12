from fastapi import FastAPI
from APIs.posts import create, fetch
from DB import models, database
from APIs import home, login, register

models.Base.metadata.create_all(bind=database.engine)
app = FastAPI()

app.include_router(home.router, prefix="/health")
app.include_router(register.router, prefix="/auth")
app.include_router(login.router, prefix="/auth")
app.include_router(create.router, prefix="/posts")
app.include_router(fetch.router, prefix="/posts")
