from typing import List
from sqlalchemy.orm import Session

from app.tasks.email_task import send_email_task
from app.services.send_email import save_task




def send_bulk_email(emails: List[str], subject: str, body: str, db: Session):
    all_tasks = []

    for email in emails:
        task = send_email_task.delay(email=email, subject=subject, body=body)

        task_data = {
            'task_id': task.id,
            'task_type': 'email'
        }

        saved = save_task(data=task_data, db=db)
        all_tasks.append(saved)

    return all_tasks