from sqlalchemy.orm import Session

from app.models.tasks import Task



def get_tasks_history(skip: int, limit: int, base_url: str, status: str, task_type: str, db: Session):
    tasks = db.query(Task)

    if status is not None:
        tasks = tasks.filter(Task.status==status.upper())

    if task_type is not None:
        tasks = tasks.filter(Task.task_type==task_type.lower())

    count = tasks.count()
    tasks = tasks.offset(skip).limit(limit).all()

    next_skip = skip + limit
    has_next = next_skip < count
    
    data = {
        'total': count,
        'next': f'{base_url}tasks/history?skip={next_skip}&limit={limit}' if has_next else None,
        'data': tasks
    }

    return data


