from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    email_address: EmailStr
    password: str = Field(min_length=6)
