from pydantic import BaseModel, EmailStr
from datetime import datetime

# BASE: Shared properties
class UserBase(BaseModel):
    email: EmailStr

# CREATE: What the user sends (Password is required)
class UserCreate(UserBase):
    password: str

# RESPONSE: What we send back (Password is HIDDEN)
class UserOut(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True