from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.deps import get_db
from app.core.security import verify_token
from app.models.user import User, UserRoleLevel
from app.schemas.user import UserRead
from typing import Optional

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """Получить текущего пользователя по токену"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = verify_token(credentials.credentials)
        user_id: int = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except Exception:
        raise credentials_exception
    
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise credentials_exception
    
    return user

def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """Получить активного пользователя"""
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Inactive user"
        )
    return current_user

def require_role_level(required_level: int):
    """Декоратор для проверки уровня роли пользователя"""
    def role_checker(current_user: User = Depends(get_current_active_user)) -> User:
        if current_user.role_level < required_level:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return current_user
    return role_checker

def require_user_role():
    """Требует роль пользователя (уровень 1)"""
    return require_role_level(UserRoleLevel.USER)

def require_admin_role():
    """Требует роль администратора (уровень 2)"""
    return require_role_level(UserRoleLevel.ADMIN)

# Удобные зависимости для использования в эндпоинтах
CurrentUser = Depends(get_current_active_user)
RequireUser = Depends(require_user_role())
RequireAdmin = Depends(require_admin_role())
