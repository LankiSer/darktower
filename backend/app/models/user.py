import enum
from sqlalchemy import Column, Integer, String, Enum, Boolean
from app.db.base import Base

class RoleEnum(str, enum.Enum):
    warrior = "warrior"
    mage = "mage"
    rogue = "rogue"
    ranger = "ranger"
    admin = "admin"  # hidden; set manually in DB

class UserRoleLevel(int, enum.Enum):
    USER = 1
    ADMIN = 2

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    hashed_password = Column(String(256), nullable=False)
    role = Column(Enum(RoleEnum), default=RoleEnum.warrior, nullable=False)
    role_level = Column(Integer, default=UserRoleLevel.USER, nullable=False)
    is_active = Column(Boolean, default=True)
