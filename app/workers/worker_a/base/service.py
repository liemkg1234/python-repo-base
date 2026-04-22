import json

from base.schema import QueueRes
from celery_app import redis


class QueueService(object):
    __instance = None

    @staticmethod
    def get_task(task_id: str) -> QueueRes:
        data = redis.get(task_id)
        if data is None:
            raise ValueError("Can't find task_id")

        data_dict = json.loads(data)
        queue_data = QueueRes(**data_dict)

        return queue_data

    @staticmethod
    def delete_task(task_id: str) -> QueueRes:
        queue_data = QueueService.get_task(task_id)
        # Delete Task
        queue_data.cancelled()

        return queue_data
