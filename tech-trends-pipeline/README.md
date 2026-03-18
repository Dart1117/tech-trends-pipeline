## Tech Trends Pipeline (Docker + Airflow + Postgres)

### Что внутри
- **Postgres**: 2 базы данных
  - **`airflow`** — метаданные Airflow
  - **`warehouse`** — витрина (`dim_*`, `fact_*`)
- **Airflow**: webserver + scheduler + init контейнер
- **DAG**: `tech_trends_etl` (ежедневно в 09:00), запускает `etl/pipeline.py`

### Быстрый старт

1) Создать `.env` рядом с `docker-compose.yml`:

```bash
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_PORT=5432

AIRFLOW_WEB_PORT=8080
AIRFLOW_ADMIN_USERNAME=admin
AIRFLOW_ADMIN_PASSWORD=admin


```
2) Поднять сервисы:

```bash
docker compose up --build
```

3) Открыть Airflow:
- `http://localhost:8080` (логин/пароль из `.env`, по умолчанию `admin/admin`)

4) Запустить DAG `tech_trends_etl` вручную или дождаться расписания.

### Проверка, что данные загрузились
Подключится к БД `warehouse` в Postgres и посмотреть таблицы:
- `dim_language`
- `dim_repository`
- `dim_date`
- `fact_repo_metrics`

Схема создаётся автоматически при первом старте Postgres из `database/init/`.
