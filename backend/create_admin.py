#!/usr/bin/env python3
"""
Скрипт для создания первого администратора
"""
import sys
import os

# Добавляем путь к приложению
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.user import User, RoleEnum, UserRoleLevel
from app.core.security import hash_password

def create_admin():
    """Создать первого администратора"""
    db = SessionLocal()
    try:
        # Проверяем, есть ли уже администраторы
        existing_admin = db.query(User).filter(User.role_level == UserRoleLevel.ADMIN).first()
        if existing_admin:
            print(f"Администратор уже существует: {existing_admin.username}")
            return
        
        # Создаем администратора
        admin_username = "admin"
        admin_email = "admin@darktower.com"
        admin_password = "admin123"  # В продакшене используйте более сложный пароль
        
        # Проверяем, не существует ли пользователь с таким именем
        existing_user = db.query(User).filter(User.username == admin_username).first()
        if existing_user:
            print(f"Пользователь {admin_username} уже существует")
            return
        
        # Создаем нового администратора
        admin_user = User(
            username=admin_username,
            email=admin_email,
            hashed_password=hash_password(admin_password),
            role=RoleEnum.admin,
            role_level=UserRoleLevel.ADMIN,
            is_active=True
        )
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        print(f"Администратор создан успешно!")
        print(f"Имя пользователя: {admin_username}")
        print(f"Email: {admin_email}")
        print(f"Пароль: {admin_password}")
        print(f"Роль: {admin_user.role}")
        print(f"Уровень роли: {admin_user.role_level}")
        
    except Exception as e:
        print(f"Ошибка при создании администратора: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_admin()
