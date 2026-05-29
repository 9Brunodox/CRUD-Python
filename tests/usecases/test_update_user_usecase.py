from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.schemas.user import UserUpdate
from app.usecases.user.update_user_usecase import UpdateUserUseCase


def test_update_user_success():
    mock_repository = MagicMock()
    user = MagicMock(user_id=1, name="Bruno", email="bruno@teste.com")
    mock_repository.get_by_id.return_value = user
    mock_repository.get_by_email.return_value = None

    new_name = "Bruno2"
    new_email = "bruno@teste2.com"

    data = UserUpdate(name=new_name, email=new_email)

    updated_user = MagicMock()
    updated_user.user_id = 1
    updated_user.name = new_name
    updated_user.email = new_email

    mock_repository.update_user.return_value = updated_user

    usecase = UpdateUserUseCase(mock_repository)
    result = usecase.execute(1, data)

    assert result.name == "Bruno2"
    assert result.email == "bruno@teste2.com"
    mock_repository.get_by_id.assert_called_once_with(1)
    mock_repository.get_by_email.assert_called_once_with("bruno@teste2.com")
    mock_repository.update_user.assert_called_once_with(user, data)


def test_update_user_duplicate_email():
    mock_repository = MagicMock()
    user = MagicMock(user_id=1, name="Bruno", email="bruno@teste.com")
    mock_repository.get_by_id.return_value = user

    existing_user = MagicMock(user_id=2, email="teste@teste.com")
    mock_repository.get_by_email.return_value = existing_user
    data = UserUpdate(email="teste@teste.com")

    usecase = UpdateUserUseCase(mock_repository)

    with pytest.raises(HTTPException) as exc:
        usecase.execute(1, data)

    assert exc.value.status_code == 400
    assert exc.value.detail == "Email already exists"
    mock_repository.update_user.assert_not_called()


def test_update_user_not_found():
    mock_repository = MagicMock()
    mock_repository.get_by_id.return_value = None

    usecase = UpdateUserUseCase(mock_repository)
    data = UserUpdate(name="Bruno2", email="bruno@teste.com")

    with pytest.raises(HTTPException) as exc:
        usecase.execute(1, data)

    assert exc.value.status_code == 404
    assert exc.value.detail == "User not found"
    mock_repository.update_user.assert_not_called()
