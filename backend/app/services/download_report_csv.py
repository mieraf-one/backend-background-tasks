import os

from fastapi import HTTPException, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from celery.result import AsyncResult


from app.celery_app import celery_app
from app.models.report import Report


def download_report_csv(task_id: str, db: Session):
    db_task = db.query(Report).filter(Report.task_id==task_id).first()

    if db_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='task not found'
        )
    
    task = AsyncResult(task_id, app=celery_app)


    if not task.ready():
        return {
            "status": task.status,
            "message": "Report still processing"
        }
    
    result = task.result

    if not os.path.exists(result['file_path']):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Report file not found'
        )


    db_task.file_path = result['file_path']
    db_task.title = result['title']
    db_task.status = task.status

    db.commit()
    db.refresh(db_task)

    
    return FileResponse(
        path=result['file_path'],
        filename=result['file_path'].split('/')[-1],
        media_type='text/csv'
    )
