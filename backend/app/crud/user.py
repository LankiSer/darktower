from sqlalchemy.orm import Session
from app.models.user import User, RoleEnum, UserRoleLevel
from app.core.security import hash_password
from app.schemas.user import UserCreate, UserUpdate
from typing import List, Optional

def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_username(db: Session, username: str) -> Optional[User]:
    return db.query(User).filter(User.username == username).first()

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()

def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    return db.query(User).offset(skip).limit(limit).all()

def create_user(db: Session, user: UserCreate) -> User:
    hashed = hash_password(user.password)
    db_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hashed,
        role=user.role,
        role_level=UserRoleLevel.USER  # По умолчанию обычный пользователь
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    
    update_data = user_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int) -> bool:
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return False
    
    db.delete(db_user)
    db.commit()
    return True

def promote_to_admin(db: Session, user_id: int) -> Optional[User]:
    """Повысить пользователя до администратора"""
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    
    db_user.role_level = UserRoleLevel.ADMIN
    db.commit()
    db.refresh(db_user)
    return db_user
