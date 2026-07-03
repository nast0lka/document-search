# Поисковик по текстам документов

Сервис для поиска по текстам документов. Данные хранятся в PostgreSQL, поисковый индекс в Elasticsearch.

## Стек

- **FastAPI** — веб-фреймворк
- **PostgreSQL** — хранение документов
- **Elasticsearch** — полнотекстовый поиск
- **Docker** — контейнеризация

## Структура проекта

```
.
├── app/
│   ├── templates/        # HTML шаблоны
│   ├── tests/            # Тесты
│   ├── config.py         # Настройки
│   ├── database.py       # Подключение к БД
│   ├── models.py         # Модели SQLAlchemy
│   ├── dao.py            # Работа с БД
│   ├── e_search.py       # Работа с Elasticsearch
│   ├── router.py         # Роуты
│   ├── conftest.py       
│   ├── import_data.py    # Скрипт импорта данных
│   └── main.py           # Точка входа
├── docker-compose.yaml
├── docker-compose.test.yaml
├── dockerfile
├── docs.json             # OpenAPI документация
├── .env
├── pytest.ini
├── requirements.txt
└── README.md
```

## Запуск

### 1. Клонировать репозиторий

```bash
git clone <url>
cd <папка проекта>
```

### 2. Создать файл `.env`

```dotenv
DB_HOST=db
DB_PORT=5432
DB_USER=admin
DB_PASS=admin
DB_NAME=test_assignment

TEST_DB_HOST=db_test
TEST_DB_PORT=5432
TEST_DB_USER=admin
TEST_DB_PASS=admin
TEST_DB_NAME=test_assignment_test

MODE=DEV
```

### 3. Поднять контейнеры

```bash
docker compose up --build -d
```

### 4. Открыть приложение

```
http://localhost:8000
```

## API

### Поиск документов

```
GET /search?query=<текст>
```

Возвращает первые 20 документов упорядоченных по дате создания.

### Удаление документа

```
POST /delete
Content-Type: application/x-www-form-urlencoded

id=<id документа>
```

Удаляет документ из PostgreSQL и Elasticsearch.

Полная документация в формате OpenAPI: `docs.json`

## Тесты

### Запустить тесты

```bash
docker compose -f docker-compose.test.yaml build
docker compose -f docker-compose.test.yaml up --abort-on-container-exit
```