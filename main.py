from fastapi import FastAPI
from APIs import home, register, login

app = FastAPI()

app.include_router(home.router, prefix="/home")
app.include_router(register.router, prefix="/register")
app.include_router(login.router, prefix="/login")
