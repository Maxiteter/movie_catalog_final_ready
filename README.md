# Каталог фильмов — CRUD API

## Краткое описание проекта

Проект представляет собой REST API для каталога фильмов.  
Приложение реализовано на FastAPI и позволяет выполнять CRUD-операции с фильмами, хранить данные в базе данных SQLite, а также использовать валидацию входных данных.

## Основные возможности приложения

- Получение списка фильмов
- Получение фильма по ID
- Добавление нового фильма
- Частичное обновление фильма
- Удаление фильма
- Фильтрация фильмов по жанру
- Фильтрация фильмов по году
- Поиск фильма по названию
- Сортировка по названию, жанру, году и рейтингу
- Валидация данных через Pydantic
- Ограничения на уровне базы данных

## Технологический стек

- Python 3.11 / 3.12
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic

## Итоговая структура проекта

```text
movie_catalog_final_ready/
├── app/
│   ├── api/
│   │   └── movies.py
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   └── database.py
│   ├── models/
│   │   └── movie.py
│   ├── schemas/
│   │   └── movie.py
│   ├── services/
│   │   └── movie_service.py
│   └── main.py
├── requirements.txt
├── README.md
├── run_server.bat
└── .gitignore
```

## Быстрый старт

### 1. Клонирование репозитория

```bash
git clone https://github.com/USERNAME/movie_catalog_final_ready.git
```

### 2. Переход в папку проекта

```bash
cd movie_catalog_final_ready
```

### 3. Создание виртуального окружения

```bash
python -m venv .venv
```

### 4. Активация виртуального окружения

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 5. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 6. Применение миграций

В проекте используется SQLAlchemy `Base.metadata.create_all`.  
Таблицы создаются автоматически при первом запуске приложения.

### 7. Запуск приложения через uvicorn

```bash
uvicorn app.main:app --reload
```

Или на Windows:

```bash
python -m uvicorn app.main:app --reload
```

После запуска документация будет доступна по адресу:

```text
http://127.0.0.1:8000/docs
```

## Основные эндпоинты

| Метод | Эндпоинт | Описание |
|---|---|---|
| GET | `/` | Проверка работы API |
| GET | `/movies/` | Получить список фильмов |
| GET | `/movies/{movie_id}` | Получить фильм по ID |
| POST | `/movies/` | Добавить фильм |
| PATCH | `/movies/{movie_id}` | Обновить фильм |
| DELETE | `/movies/{movie_id}` | Удалить фильм |

## Пример создания фильма

POST `/movies/`

```json
{
  "title": "Интерстеллар",
  "genre": "Фантастика",
  "year": 2014,
  "rating": 8.7,
  "description": "Фильм о космосе, времени и любви."
}
```

## Фильтрация и сортировка

### Фильтр по жанру

```text
GET /movies/?genre=Фантастика
```

### Фильтр по году

```text
GET /movies/?year=2014
```

### Поиск по названию

```text
GET /movies/?search=интер
```

### Сортировка по рейтингу

```text
GET /movies/?sort_by=rating&sort_order=desc
```

### Сортировка по году

```text
GET /movies/?sort_by=year&sort_order=asc
```

## Модель данных

| Поле | Тип | Описание |
|---|---|---|
| id | int | Уникальный идентификатор |
| title | str | Название фильма |
| genre | str | Жанр |
| year | int | Год выпуска |
| rating | float | Рейтинг от 0 до 10 |
| description | str / null | Описание фильма |

## Ограничения базы данных

В таблице `movies` установлены ограничения:

- `title` не может быть пустым
- `genre` не может быть пустым
- `year` не может быть меньше 1888
- `rating` должен быть от 0 до 10
- `id` является первичным ключом

## Проверка работы

1. Запустите сервер:

```bash
python -m uvicorn app.main:app --reload
```

2. Откройте Swagger UI:

```text
http://127.0.0.1:8000/docs
```

3. Создайте фильм через `POST /movies/`.
4. Проверьте список фильмов через `GET /movies/`.
5. Проверьте фильтрацию и сортировку через query-параметры.
