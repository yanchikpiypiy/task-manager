from datetime import datetime
from pydantic import BaseModel, EmailStr, constr
from typing import Optional


class UserBase(BaseModel):
    username: constr(min_length=3, max_length=50)
    email: EmailStr


class UserCreate(UserBase):
    password: constr(min_length=6)


class UserResponse(UserBase):
    id: int
    created_date: Optional[datetime]
    updated_date: Optional[datetime]

    class Config:
        orm_mode = True


class UserUpdate(BaseModel):
    username: Optional[constr(min_length=3, max_length=50)] = None
    email: Optional[EmailStr] = None
    password: Optional[constr(min_length=6)] = None
