from datetime import datetime
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.database.connection import get_db
from app.main import app


client = TestClient(app)


def override_get_db():
    yield None


app.dependency_overrides[get_db] = override_get_db


def test_create_user():
    fake_user = type(
        "User",
        (),
        {
            "user_id": 1,
            "name": "Bruno",
            "email": "bruno@teste.com",
            "date_at": datetime(2026, 4, 16, 12, 0, 0),
        },
    )()

    with patch("app.api.user_routes.CreateUserUseCase.execute", return_value=fake_user) as mock_create:
        response = client.post(
            "/users",
            json={"name": "Bruno", "email": "bruno@teste.com"},
        )

    assert response.status_code == 200
    assert response.json()["user_id"] == 1
    assert response.json()["name"] == "Bruno"
    assert response.json()["email"] == "bruno@teste.com"
    mock_create.assert_called_once()


def test_get_users_route():
    fake_user = type(
        "User",
        (),
        {
            "user_id": 1,
            "name": "Bruno",
            "email": "bruno@teste.com",
            "date_at": datetime(2026, 4, 16, 12, 0, 0),
        },
    )()

    with patch("app.api.user_routes.ListUserUseCase.execute", return_value=[fake_user]) as mock_list:
        response = client.get("/users")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["user_id"] == 1
    assert response.json()[0]["name"] == "Bruno"
    assert response.json()[0]["email"] == "bruno@teste.com"
    mock_list.assert_called_once()
