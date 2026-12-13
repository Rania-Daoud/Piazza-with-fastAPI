from APIs import health
from fastapi import FastAPI
from DB import models, database
from APIs.auth import login, register
from APIs.posts import fetch, react, create, comment, fetch_one, most_active


def create_app(engine):
    models.Base.metadata.create_all(bind=engine)
    app = FastAPI()

    app.include_router(health.router, prefix="/health")
    app.include_router(register.router, prefix="/auth")
    app.include_router(login.router, prefix="/auth")
    app.include_router(create.router, prefix="/posts")
    app.include_router(fetch.router, prefix="/posts")
    app.include_router(fetch_one.router, prefix="/posts")
    app.include_router(react.router, prefix="/posts")
    app.include_router(comment.router, prefix="/posts")
    app.include_router(most_active.router, prefix="/topics")

    return app


create_app(database.engine)
