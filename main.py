from fastapi import FastAPI
from APIs import home, register, login
from DB import models, database

models.Base.metadata.create_all(bind=database.engine)
app = FastAPI()

app.include_router(home.router, prefix="/home")
app.include_router(register.router, prefix="/register")
app.include_router(login.router, prefix="/login")
