from sqlalchemy.orm import Session

from app.tasks.email_task import send_email_task
from app.services.send_email import save_task



def send_schedule_email(email: str, subject: str, body: str, delay_seconds: int, db: Session):
    new_task = send_email_task.apply_async(
                    kwargs={'email': email, 'subject': subject, 'body': body},
                    countdown=delay_seconds
                )
    
    task_data = {
        'task_id': new_task.id,
        'task_type': 'email'
    }

    return save_task(task_data, db)