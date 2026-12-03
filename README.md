# Todo App Backend

Бэкенд-приложение для управления задачами и категориями, написанное на FastAPI.

## Стек технологий
* **Python 3**
* **FastAPI** — веб-фреймворк для создания API
* **Uvicorn** — ASGI-сервер
* **Pydantic** — валидация данных

## Установка и запуск

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com
   cd todo-app-backend
   ```

2. Создайте и активируйте виртуальное окружение:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Запустите сервер:
   ```bash
   uvicorn app.main:app --reload
   ```

После запуска документация Swagger будет доступна по адресу: `http://127.0.0`
