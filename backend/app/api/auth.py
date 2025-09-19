from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from app.crud import user as crud_user
from app.schemas.user import UserCreate, UserRead, Token, UserUpdate
from app.deps import get_db
from app.models.user import RoleEnum, User
from app.core.security import verify_password, create_access_token
from app.core.role_middleware import CurrentUser, RequireAdmin
from typing import List

router = APIRouter(prefix="/auth", tags=["auth"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

@router.post("/register", response_model=UserRead)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    if crud_user.get_user_by_username(db, user_in.username):
        raise HTTPException(status_code=400, detail="Username already taken")
    if crud_user.get_user_by_email(db, user_in.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    # frontend must not send RoleEnum.admin
    if user_in.role == RoleEnum.admin:
        raise HTTPException(status_code=403, detail="Role not allowed")
    user = crud_user.create_user(db, user_in)
    return user

@router.post("/token", response_model=Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud_user.get_user_by_username(db, form_data.username)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")

    token = create_access_token({ "sub": user.id })
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": user
    }

@router.get("/me", response_model=UserRead)
def get_current_user_info(current_user: User = CurrentUser):
    """Получить информацию о текущем пользователе"""
    return current_user

@router.get("/users", response_model=List[UserRead])
def get_all_users(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user: User = RequireAdmin
):
    """Получить список всех пользователей (только для администраторов)"""
    users = crud_user.get_users(db, skip=skip, limit=limit)
    return users

@router.put("/users/{user_id}", response_model=UserRead)
def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = RequireAdmin
):
    """Обновить пользователя (только для администраторов)"""
    user = crud_user.update_user(db, user_id, user_update)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = RequireAdmin
):
    """Удалить пользователя (только для администраторов)"""
    if not crud_user.delete_user(db, user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}

@router.post("/users/{user_id}/promote")
def promote_user_to_admin(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = RequireAdmin
):
    """Повысить пользователя до администратора (только для администраторов)"""
    user = crud_user.promote_to_admin(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": f"User {user.username} promoted to admin"}
