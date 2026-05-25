from fastapi_mail import FastMail, MessageSchema, MessageType
import asyncio

from app.celery_app import celery_app
from app.core.email_config import conf


def run_async(coro):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()


@celery_app.task(bind=True)
def send_email_task(self, email: str, subject: str, body: str):
    msg = MessageSchema(
        subject=subject,
        recipients=[email],
        body=body,
        subtype=MessageType.plain
    )

    try:
       asyncio.run(FastMail(conf).send_message(msg))
       return {'status': 'email sent', 'email': email}
    except Exception as e:
        raise self.retry(exc=e, countdown=5, max_retries=3)
