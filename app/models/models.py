import enum
import uuid
from sqlalchemy import Integer, String, Enum
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class StatusTask(str, enum.Enum):
    CREATED = 'Создано'
    IN_WORK = 'В работе'
    TASK_COMPLETE = 'Завершено'


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name_task: Mapped[str] = mapped_column(String(128), index=True)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    status_task: Mapped[StatusTask] = mapped_column(Enum(StatusTask, name="statustask"), default=StatusTask.CREATED, server_default=StatusTask.CREATED)