from fastapi import status
from fastapi.testclient import TestClient

def test_read_main(test_client = TestClient):
    """Тест главной страницы"""
    response = test_client.get("/")
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_docs_available(test_client = TestClient):
    """Тест доступности документации"""
    response = test_client.get("/docs")
    assert response.status_code == status.HTTP_200_OK

def test_redoc_available(test_client = TestClient):
    """Тест доступности ReDoc"""
    response = test_client.get("/redoc")
    assert response.status_code == status.HTTP_200_OK