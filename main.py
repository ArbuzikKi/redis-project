import time
from fastapi import FastAPI, Depends, HTTPException, Request
import redis

# Подключение к локальному Redis
r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

app = FastAPI(
    title="HighLoad Integration Service",
    description="Микросервис на FastAPI и Redis для кэширования и защиты API",
)

# 1. Защита API: Rate Limiter (Fixed Window Counter)
def rate_limiter(request: Request):
    client_ip = request.client.host
    key = f"rate_limit:{client_ip}"

    # Атомарно увеличиваем счетчик
    current_requests = r.incr(key)

    if current_requests == 1:
        r.expire(key, 60)

    if current_requests > 5:
        ttl = r.ttl(key)
        raise HTTPException(
            status_code=429,
            detail=f"Слишком много запросов. Лимит: 5 в минуту. Подождите {ttl} сек.",
        )
    return True

# 2. Кэширование (Cache-Aside)
@app.get("/analytics/{report_id}", dependencies=[Depends(rate_limiter)])
def get_analytics_report(report_id: int):
    cache_key = f"report_data:{report_id}"

    # Проверка кэша
    cached_data = r.get(cache_key)
    if cached_data:
        return {
            "source": " REDIS CACHE (0.001 sec)",
            "report_id": report_id,
            "data": cached_data,
        }

    # Имитация долгий работы с БД (Cache Miss)
    time.sleep(2)
    generated_data = f"Аналитический отчет №{report_id}: [Sales: $1.2M, Churn: 4.2%]"

    # Сохранение в Redis с TTL = 30 сек
    r.setex(cache_key, 30, generated_data)

    return {
        "source": " DATABASE SIMULATION (2.000 sec)",
        "report_id": report_id,
        "data": generated_data,
    }
