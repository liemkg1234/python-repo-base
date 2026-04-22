import os

from celery import Celery
from redis import Redis

redis = Redis.from_url(os.getenv("REDIS_URL"))

# Celery app
celery_execute = Celery(
    broker=os.getenv("RABBITMQ_URL"),
    backend=os.getenv("REDIS_URL")
)
