from typing import List

from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.tasks import BulkEmailTaskIn, EmailTaskIn, PaginatedTaskOut, ReportIn, ReportTaskOut, ScheduleEmailTaskIn, TaskOut
from app.services.send_email import send_email
from app.services.update_email_status import check_email_status
from app.services.send_bulk_email import send_bulk_email
from app.services.send_schedule_email import send_schedule_email
from app.services.get_tasks_history import get_tasks_history
from app.services.download_report_csv import download_report_csv
from app.services.generate_report_task import generate_report_csv



router = APIRouter(
    prefix='/tasks',
    tags=['Tasks']
)


@router.post('/send-email')
def send_email_route(data: EmailTaskIn, db: Session = Depends(get_db)):
    return send_email(data=data, db=db)


@router.get('/{task_id}/status', response_model=TaskOut)
def get_task_status_route(task_id: str, db: Session = Depends(get_db)):
    return check_email_status(task_id=task_id, db=db)


@router.post('/send-bulk-email', response_model=List[TaskOut])
def send_bulk_email_route(data: BulkEmailTaskIn, db: Session = Depends(get_db)):
    return send_bulk_email(emails=data.emails, subject=data.subject, body=data.body, db=db)


@router.post('/send-schedule-email', response_model=TaskOut)
def send_schedule_email_route(data: ScheduleEmailTaskIn, db: Session = Depends(get_db)):
    return send_schedule_email(data.email, data.subject, data.body, data.delay_seconds, db)


@router.get('/history', response_model=PaginatedTaskOut)
def get_tasks_history_route(
        request: Request,
        skip: int = 0,
        limit: int = 5,
        status: str = None,
        task_type: str = None,
        db: Session = Depends(get_db)
    ):

    return get_tasks_history(skip, limit, request.base_url, status, task_type, db)




@router.post('/generate-report')
def generate_history_csv(
        data: ReportIn,
        db: Session = Depends(get_db)
    ):

    return generate_report_csv(title=data.title, data=data.data, db=db)



@router.get('/{task_id}/download')
def download_report_route(
        task_id: str,
        db: Session = Depends(get_db)
    ):

    return download_report_csv(task_id, db)