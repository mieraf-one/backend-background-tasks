from datetime import datetime
import json
from typing import Any, List, Optional

from pydantic import BaseModel, EmailStr, field_validator


class EmailTaskIn(BaseModel):
    email: EmailStr
    subject: str
    body: str

class ReportTaskIn(BaseModel):
    title: str
    data: list[dict[str, Any]]

class ImageTaskIn(BaseModel):
    image_url: str
    width: int
    height: int

class BulkEmailTaskIn(BaseModel):
    emails: List[EmailStr]
    subject: str
    body: str


class ScheduleEmailTaskIn(BaseModel):
    email: EmailStr
    subject: str
    body: str
    delay_seconds: int


class TaskOut(BaseModel):
    id: int
    task_id: str
    task_type: Optional[str] = None
    status: str
    result: Optional[dict[str, Any]] = None
    created_at: Optional[datetime] = None

    @field_validator('result', mode='before')
    @classmethod
    def parse_result(cls, value):
        if isinstance(value, str):
            return json.loads(value)
        
        return value

    class Config:
        from_attributes = True
    
class PaginatedTaskOut(BaseModel):
    total: int
    next: Optional[str] = None
    data: List[TaskOut]


class ReportIn(BaseModel):
    title: str
    data: List[dict]

class ReportTaskOut(BaseModel):
    id: int
    title: Optional[str] = None
    file_path: Optional[str] = None
    task_id: str
    status: str
    created_at: datetime