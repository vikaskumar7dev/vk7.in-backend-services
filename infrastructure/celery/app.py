import os
from celery import Celery
from common.config import settings

# Usually settings would have REDIS_URL, but we can hardcode for this setup if not present.
# Assuming redis is running on localhost or 'redis' depending on if we are in docker or not.
# Since we are running the FastAPI app locally, we'll point to localhost:6379 where redis is exposed.
broker_url = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0")
backend_url = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")

celery_app = Celery(
    "worker",
    broker=broker_url,
    backend=backend_url,
    include=["app.tasks.document_tasks"]
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)
