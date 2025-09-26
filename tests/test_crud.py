import pytest
from fastapi import status
from app.models.models import StatusTask
from app.schemas.schemas_tasks import TaskCreate, TaskUpdate
from app.crud.task_crud import create_task, get_task, get_tasks, update_task, delete_task


@pytest.mark.asyncio
class TestCRUDOperations:
    """Тесты CRUD операций с базой данных"""

    async def test_create_task(self, db_session):
        """Тест создания элемента"""
        task_data = TaskCreate(name_task="Test Task", description="Test Description", status_task=StatusTask.CREATED)
        created_task = await create_task(db_session, task_data)

        assert created_task.id is not None
        assert created_task.name_task == "Test Task"
        assert created_task.description == "Test Description"

    async def test_get_task(self, db_session):
        """Тест получения элемента"""
        # Сначала создаем элемент
        task_data = TaskCreate(name_task="Test Get", description="Get Test", status_task=StatusTask.CREATED)
        created_task = await create_task(db_session, task_data)

        # Пытаемся получить его
        retrieved_task = await get_task(db_session, created_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == created_task.id
        assert retrieved_task.name_task == "Test Get"

    async def test_get_nonexistent_task(self, db_session):
        """Тест получения несуществующего элемента"""
        task = await get_task(db_session, 9999)
        assert task is None

    async def test_get_tasks(self, db_session):
        """Тест получения списка элементов"""
        # Создаем несколько элементов
        await create_task(db_session, TaskCreate(name_task="Item 1", status_task=StatusTask.CREATED))
        await create_task(db_session, TaskCreate(name_task="Item 2", status_task=StatusTask.CREATED))

        tasks = await get_tasks(db_session)
        assert len(tasks) >= 2

    async def test_update_task(self, db_session):
        """Тест обновления элемента"""
        # Создаем элемент
        created_task = await create_task(db_session, TaskCreate(name_task="Old Title", status_task=StatusTask.CREATED))

        # Обновляем
        update_task_test = TaskUpdate(name_task="New Title", description="New Description", status_task=StatusTask.IN_WORK)
        updated_task = await update_task(db_session, created_task.id, update_task_test)

        assert updated_task is not None
        assert updated_task.name_task == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.status_task == StatusTask.IN_WORK

    async def test_update_nonexistent_task(self, db_session):
        """Тест обновления несуществующего элемента"""
        update_task_test = TaskUpdate(name_task="New Title")
        result = await update_task(db_session, 9999, update_task_test)
        assert result is None

    async def test_delete_task(self, db_session):
        """Тест удаления элемента"""
        # Создаем элемент
        created_task = await create_task(db_session, TaskCreate(name_task="To Delete", status_task=StatusTask.CREATED))

        # Удаляем
        result = await delete_task(db_session, created_task.id)
        assert result is True

        # Проверяем, что элемент удален
        deleted_task = await get_task(db_session, created_task.id)
        assert deleted_task is None

    async def test_delete_nonexistent_task(self, db_session):
        """Тест удаления несуществующего элемента"""
        result = await delete_task(db_session, 9999)
        assert result is False


@pytest.mark.asyncio
class TestAPIRoutes:
    """Тесты API ручек"""

    async def test_create_task_via_api(self, async_client):
        """Тест создания элемента через API"""
        item_task = {"name_task": "API task", "description": "API Test"}
        response = await async_client.post("/api/v1/tasks/", json=item_task)

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name_task"] == "API task"
        assert data["description"] == "API Test"
        assert "id" in data

    async def test_get_tasks_via_api(self, async_client):
        """Тест получения списка элементов через API"""
        response = await async_client.get("/api/v1/tasks/")
        assert response.status_code == status.HTTP_200_OK
        assert isinstance(response.json(), list)

    async def test_get_task_via_api(self, async_client):
        """Тест получения конкретного элемента через API"""
        # Сначала создаем элемент
        create_response = await async_client.post("/api/v1/tasks/", json={
            "name_task": "Test Get",
            "description": "For Get Test"
        })
        task_id = create_response.json()["id"]

        # Получаем его
        get_response = await async_client.get(f"/api/v1/items/{task_id}")
        assert get_response.status_code == status.HTTP_200_OK
        data = get_response.json()
        assert data["id"] == task_id
        assert data["title"] == "Test Get"

    async def test_get_nonexistent_task_via_api(self, async_client):
        """Тест получения несуществующего элемента через API"""
        response = await async_client.get("/api/v1/tasks/9999")
        assert response.status_code == status.HTTP_404_NOT_FOUND

    async def test_update_task_via_api(self, async_client):
        """Тест обновления элемента через API"""
        # Создаем элемент
        create_response = await async_client.post("/api/v1/tasks/", json={
            "name_task": "Old Title"
        })
        task_id = create_response.json()["id"]

        # Обновляем
        update_response = await async_client.put(f"/api/v1/tasks/{task_id}", json={
            "name_task": "Updated Title",
            "description": "New Description"
        })

        assert update_response.status_code == status.HTTP_200_OK
        data = update_response.json()
        assert data["title"] == "Updated Title"
        assert data["description"] == "New Description"

    async def test_delete_task_via_api(self, async_client):
        """Тест удаления элемента через API"""
        # Создаем элемент
        create_response = await async_client.post("/api/v1/tasks/", json={
            "name_task": "To Delete"
        })
        task_id = create_response.json()["id"]

        # Удаляем
        delete_response = await async_client.delete(f"/api/v1/tasks/{task_id}")
        assert delete_response.status_code == status.HTTP_204_NO_CONTENT

        # Проверяем, что элемент удален
        get_response = await async_client.get(f"/api/v1/tasks/{task_id}")
        assert get_response.status_code == status.HTTP_404_NOT_FOUND