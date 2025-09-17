from datetime import datetime

# If you want to use Optional, import it properly:
from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    username: str
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    created_date: datetime | None
    updated_date: datetime | None

    class Config:
        orm_mode = True


class UserUpdate(BaseModel):
    # Use modern union syntax (Python 3.10+)
    username: str | None = None
    email: EmailStr | None = None
    password: str | None = None


class Token(BaseModel):
    access_token: str
    token_type: str
