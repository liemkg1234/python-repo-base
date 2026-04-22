import random
import time
from textwrap import dedent
from typing import Any

from base.schema import QueueRes, TaskStatusEnum
from base.service import QueueService
from celery import Task
from celery.exceptions import MaxRetriesExceededError
from celery_app import celery_execute
from pydantic import BaseModel


class WeatherRequest(BaseModel):
    city: str
    country: str


@celery_execute.task(
    name="weather.get_weather_queue",
    max_retries=2,
    retry_backoff=True,
    bind=True
)
def get_weather(self: Task, **kwargs: Any):
    """
    Get Weather Worker

    input:
        - task_id: str
        - request (dict): WeatherRequest
    """

    task_id = kwargs.get("task_id")
    request_str = kwargs.get("request")

    # Raw data -> Pydantic
    request = WeatherRequest.model_validate_json(request_str)
    queue_data: QueueRes = QueueService.get_task(task_id)

    # Only exec when status in [PENDING, PROCESSING]
    if queue_data.status not in [TaskStatusEnum.PENDING, TaskStatusEnum.PROCESSING]:
        print(f"Task status is {queue_data.status}, skip!!!")
        return

    try:
        # Update status → PROCESSING
        process_status = {
            "percent": 0,
            "phase": "Init",
            "message": "",
        }
        queue_data.processing(process_status=process_status)

        # Giả sử chạy job (ví dụ delay 5s)
        print(f"Worker is processing task_id={task_id}")
        time.sleep(5)

        process_status = {
            "percent": 50,
            "phase": "Sleep",
            "message": "",
        }
        queue_data.processing(process_status=process_status)
        print(f"Worker is processing task_id={task_id}")
        time.sleep(5)

        # Mô phỏng lỗi xảy ra 50% xác suất
        if random.random() < 0.5:
            raise Exception("Simulated random failure at 50% progress.")

        # Giả sử kết quả
        response = {
            "example": "Day la task chay trong queue",
            "city": request.city,
            "country": request.country,
            "temperature": 25.5,
            "condition": "Sunny",
            "humidity": 65,
            "wind_speed": 12.3
        }

        # Success
        queue_data.success(data=response)
        return

    except Exception as e:
        try:
            raise self.retry(exc=e, countdown=5)
        except MaxRetriesExceededError:
            detail = dedent(f"""
            Error: Max retries
            Location: Worker
            Detail: {e}
            """).strip()
            queue_data.kill(detail=detail)
            return
