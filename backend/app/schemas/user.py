from pydantic import BaseModel, EmailStr
from app.models.user import RoleEnum, UserRoleLevel
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: RoleEnum = RoleEnum.warrior

class UserRead(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: RoleEnum
    role_level: int
    is_active: bool

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[RoleEnum] = None
    role_level: Optional[int] = None
    is_active: Optional[bool] = None

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserRead
