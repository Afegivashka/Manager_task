from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

import app.crud.task_crud as crud
from app.core.database import get_db
from app.schemas.schemas_tasks import TaskCreate, TaskOut, TaskUpdate

router = APIRouter()

@router.post("/", response_model=TaskOut, status_code=201)
async def create_task(task_create: TaskCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_task(db, task_create)

@router.get("/", response_model=list[TaskOut])
async def read_tasks(skip: int = 0, limit: int = 50, db: AsyncSession = Depends(get_db)):
    return await crud.get_tasks(db, skip, limit)

@router.get("/{task_id}", response_model=TaskOut)
async def read_task(task_id: int, db: AsyncSession = Depends(get_db)):
    task = await crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Item not found")
    return task

@router.put("/{task_id}", response_model=TaskOut)
async def update_task(
    task_id: int, task_update: TaskUpdate, db: AsyncSession = Depends(get_db)
):
    task = await crud.update_task(db, task_id, task_update)
    if not task:
        raise HTTPException(status_code=404, detail="Item not found")
    return task

@router.delete("/{task_id}", status_code=204)
async def delete_task(task_id: int, db: AsyncSession = Depends(get_db)):
    if not await crud.delete_task(db, task_id):
        raise HTTPException(status_code=404, detail="Item not found")