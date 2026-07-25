# HighLoad FastAPI + Redis Integration Service

микросервис на **FastAPI** и **Redis**, демонстрирующий ключевые паттерны проектирования распределенных систем: **кэширование тяжелых запросов (Cache-Aside)** и **ограничение частоты запросов (Rate Limiting)**.

##  Функционал

1. **Cache-Aside Pattern (TTL-кэширование):**
   - Снижение нагрузки на основную БД при повторных аналитических запросах.
   - Задержка первого запроса (Cache Miss): ~2.0 сек.
   - Задержка повторных запросов (Cache Hit): `< 1 мс`.
   - Автоматический сброс кэша по TTL (30 секунд).

2. **Rate Limiting (Fixed Window Counter):**
   - Защита эндпоинтов от спама и DDoS.
   - Лимит: не более **5 запросов в минуту** с одного IP.
   - Атомарный подсчет в Redis (`INCR`) с окном сброса 60 секунд (`EXPIRE`).
   - Ответ `HTTP 429 Too Many Requests` при превышении лимита.

##  Технологический стек

- Python 3.10+
- FastAPI / Uvicorn
- Redis (In-Memory Data Store)
- redis-py
- Linux / WSL2

## Быстрый запуск

### 1. Запуск Redis
```bash
sudo service redis-server start
