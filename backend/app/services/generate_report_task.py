from app.tasks.report_task import generate_report_task
from sqlalchemy.orm import Session

from app.models.report import Report


def generate_report_csv(title: str, data: list, db: Session):
    csv_data = generate_report_task.delay(title=title, data=data)

    print(csv_data)
    
    task = {
        'task_id': csv_data.id
    }

    return save_task(task, db)


def save_task(data, db: Session):
    new_data = Report(**data)

    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return new_data