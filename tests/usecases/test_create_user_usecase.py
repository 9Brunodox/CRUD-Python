from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.schemas.user import UserCreate
from app.usecases.user.create_user_usecase import CreateUserUseCase


def test_create_user_success():
    mock_repository = MagicMock()
    mock_repository.get_by_email.return_value = None

    created_user = MagicMock()
    created_user.user_id = 1
    created_user.name = "Bruno"
    created_user.email = "bruno@teste.com"
    created_user.date_at = "2026-04-16T12:00:00"

    mock_repository.create_user.return_value = created_user

    usecase = CreateUserUseCase(mock_repository)
    data = UserCreate(name="Bruno", email="bruno@teste.com")

    result = usecase.execute(data)

    assert result.email == "bruno@teste.com"
    mock_repository.get_by_email.assert_called_once_with("bruno@teste.com")
    mock_repository.create_user.assert_called_once_with(data)


def test_create_user_duplicate_email():
    mock_repository = MagicMock()

    existing_user = MagicMock()
    existing_user.user_id = 1
    existing_user.email = "bruno@teste.com"

    mock_repository.get_by_email.return_value = existing_user

    usecase = CreateUserUseCase(mock_repository)
    data = UserCreate(name="Bruno", email="bruno@teste.com")

    with pytest.raises(HTTPException) as exc:
        usecase.execute(data)

    assert exc.value.status_code == 400
    assert exc.value.detail == "Email already exists"
    mock_repository.create_user.assert_not_called()
