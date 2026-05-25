import json

from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from celery.result import AsyncResult

from app.celery_app import celery_app
from app.models.tasks import Task



def update_task(task: AsyncResult, db: Session):
    db_task = db.query(Task).filter(Task.task_id==task.id).first()

    if db_task is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Task not found'
        )
    
    db_task.status = task.status

    if task.successful():
        db_task.result = json.dumps(task.result)
    elif task.failed():
        db_task.result = str(task.result)

    db.commit()
    db.refresh(db_task)

    return db_task



def check_email_status(task_id: str, db: Session):
    task = AsyncResult(id=task_id, app=celery_app)

    if not task.ready():
        return {
            'task_id': task.id,
            'status': task.status
        }
    
    return update_task(task=task, db=db)
