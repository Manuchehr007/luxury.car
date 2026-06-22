# Luxury Car Rental   

## О проекте
Luxury Car Rental — это веб-приложение для аренды автомобилей. Backend реализован на FastAPI с PostgreSQL, а frontend — на React.

## Структура проекта
```
luxury.car/
│── backend/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── database.py
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── .env
│
│── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── CarList.js
│   │   │   ├── Register.js
│   │   ├── App.js
│   │   ├── index.js
│   ├── public/
│   │   ├── index.html
│   ├── package.json
│   ├── Dockerfile
│   ├── .env
│
│── docker-compose.yml
│── README.md
│── .gitignore
```

## Запуск проекта

### 1. Клонирование репозитория
```sh
git clone https://github.com/your-repo/luxury.car.git
cd luxury.car
```

### 2. Настройка окружения
Создайте файлы `.env` в `backend/` и `frontend/`.

Пример `.env` для `backend/.env`:
```
DATABASE_URL=postgresql://user:password@db/luxury_car
```

Пример `.env` для `frontend/.env`:
```
REACT_APP_API_URL=http://localhost:8000
```

### 3. Запуск через Docker Compose
```sh
docker-compose up --build
```

Проект запустится на:
- Backend: `http://localhost:8000`
- Frontend: `http://localhost:3000`
- PostgreSQL: `localhost:5432`

### 4. Остановка контейнеров
```sh
docker-compose down
```

## API эндпоинты
- `POST /users/` — Создать пользователя
- `GET /cars/` — Получить список автомобилей
- `POST /bookings/` — Забронировать автомобиль

## Разработка и тестирование
### Запуск backend локально (без Docker)
```sh
cd backend
python -m venv venv
source venv/bin/activate  # Для Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Запуск frontend локально (без Docker)
```sh
cd frontend
npm install
npm start
```

### Линтинг и форматирование кода
```sh
cd frontend
npm run lint
cd ../backend
black .
```

