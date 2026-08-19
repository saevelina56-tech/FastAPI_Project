from pydantic import BaseModel, EmailStr
from typing import Optional

class AccountBase(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str = "user"

class AccountCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str = "user"

class AccountOut(BaseModel):
    username: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True
        
class AccountLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str