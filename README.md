# Todo App Backend

Бэкенд-приложение для управления задачами и категориями, написанное на FastAPI с поддержкой PostgreSQL и кэшированием через Redis.

## Стек технологий
* **Python 3**
* **FastAPI** — веб-фреймворк для создания API
* **PostgreSQL** — реляционная база данных (SQLAlchemy + Psycopg)
* **Redis** — кэширование списков задач и категорий
* **Pydantic / Pydantic Settings** — валидация данных и управление конфигурацией
* **Uvicorn** — ASGI-сервер
* **Docker** — запуск баз данных в контейнерах

## Установка и запуск

1. Клонируйте репозиторий и перейдите в папку проекта:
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

4. Настройте переменные окружения:
   Скопируйте файл `.env.example` в `.env` и при необходимости укажите свои параметры подключения к базе данных:
   ```bash
   cp .env.example .env
   ```

5. Запустите PostgreSQL и Redis в Docker:
   ```bash
   docker run -d --name pg-container -e POSTGRES_PASSWORD=admin -v pg-data:/var/lib/postgresql/data -p 15432:5432 postgres
   docker run -d --name todo-redis -p 6379:6379 redis:7
   ```

6. Запустите сервер приложения:
   ```bash
   uvicorn app.main:app --port 8080 --reload
   ```

После запуска интерактивная документация Swagger UI будет доступна по адресу: `http://127.0.0`
