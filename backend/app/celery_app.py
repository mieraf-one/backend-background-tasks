from celery import Celery
from app.core.config import settings


celery_app = Celery(
    'tasks',
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=[
        'app.tasks.email_task',
        'app.tasks.report_task'
    ]
)


celery_app.conf.update(
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    result_expires=300,
    timezone='UTC',
    task_always_eager=False,
)