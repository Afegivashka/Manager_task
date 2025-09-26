from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from app.models.models import Task
from app.schemas.schemas_tasks import TaskCreate, TaskUpdate

async def create_task(db: AsyncSession, obj_in: TaskCreate) -> Task:
    db_obj = Task(**obj_in.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

async def get_task(db:AsyncSession, task_id: int) -> Task | None:
    result = await db.execute(select(Task).where(Task.id == task_id))
    return result.scalar_one_or_none()

async def get_tasks(db:AsyncSession, skip: int = 0, limit: int = 50):
    result = await db.execute(select(Task).offset(skip).limit(limit))
    return result.scalars().all()

async def update_task(db:AsyncSession, task_id: int, obj_in: TaskUpdate) -> Task| None:
    stmt = (
        update(Task)
        .where(Task.id == task_id)
        .values(**{k: v for k, v in obj_in.model_dump(exclude_unset=True).items()})
        .execution_options(synchronize_session="fetch")
    )
    await db.execute(stmt)
    await db.commit()
    return await get_task(db, task_id)

async def delete_task(db:AsyncSession, task_id = int) -> bool:
    stmt = delete(Task).where(Task.id == task_id)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount > 0