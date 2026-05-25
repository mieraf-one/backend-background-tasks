from sqlalchemy.orm import Session

from app.models.tasks import Task
from app.tasks.email_task import send_email_task
from app.schemas.tasks import EmailTaskIn


def save_task(data: dict, db: Session):
    new_task = Task(**data)
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


def send_email(data: EmailTaskIn, db: Session):
    task = send_email_task.delay(email=data.email, subject=data.subject, body=data.body)

    task_data = {
        'task_id': task.id,
        'task_type': 'email',
    }

    return save_task(task_data, db)
