# DarkTower — шаблон (Vue3 + FastAPI)

Это минимальный шаблон проекта **DarkTower** — фронтенд на Vue 3 (Vite) и бэкенд на FastAPI. Включена реализация регистрации и авторизации (JWT), миграция Alembic для таблицы пользователей и простая фронтенд-верстка.

## Что внутри
- backend/ — FastAPI приложение, миграции Alembic
- frontend/ — Vite + Vue 3, страницы регистрации/логина и главный экран
- .env.example — пример переменных окружения

## Как запустить (локально)
1. Настрой PostgreSQL и создайте базу `darktower`.
2. Скопируйте `backend/.env.example` -> `backend/.env` и заполните DATABASE_URL и SECRET_KEY.
3. Установите зависимости backend:
   ```
   pip install -r backend/requirements.txt
   ```
4. Запустите миграции:
   ```
   alembic -c backend/alembic.ini upgrade head
   ```
5. Запустите backend:
   ```
   uvicorn app.main:app --reload --app-dir backend/app
   ```
6. Для фронтенда:
   ```
   cd frontend
   npm install
   npm run dev
   ```

> Внимание: это заготовка. В ней минимально реализованы регистрация и логин. Рекомендую добавить endpoint `/users/me`, проверку токена в зависимостях, и произвести дополнительные настройки безопасности.

