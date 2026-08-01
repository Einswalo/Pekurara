from pydantic import BaseModel, EmailStr
from uuid import UUID

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str
    phone: str | None = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    role: str
    phone: str | None = None

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
