from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.models.models import StatusTask


class TaskBase(BaseModel):
    name_task: str
    description: Optional[str] = None
    status_task: StatusTask

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    name_task: Optional[str] = None
    description: Optional[str] = None
    status_task: Optional[StatusTask] = StatusTask

class TaskOut(TaskBase):
    id: int
    model_config = ConfigDict(from_attributes=True)