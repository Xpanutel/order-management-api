# Order Management API

REST API для управления заказами клиентов.  
Реализовано на FastAPI, PostgreSQL и Docker.

---

## 🚀 Возможности

- Добавление новых заказов  
- Просмотр списка заказов с фильтрацией по клиенту, дате и статусу  
- Обновление статуса заказа (`в обработке`, `выполнен`, `отменен`)  
- Удаление заказов  
- Статистика количества заказов по статусам  

---

## 📦 Технологии

- Python 3.11  
- FastAPI  
- SQLAlchemy  
- PostgreSQL  
- Docker & Docker Compose  

---

## 📋 Быстрый старт

### 1. Клонируйте репозиторий

```bash
git clone <url_репозитория>
cd <папка_проекта>
```

2. Создайте .env файл в корне с параметрами базы:
```bash
DATABASE_URL=postgresql://user:password@db:5432/orders_db
```

3. Запустите проект через Docker Compose
```bash
docker-compose up --build
```

- Контейнер с PostgreSQL запускается автоматически
- API будет доступен на: http://localhost:8000

