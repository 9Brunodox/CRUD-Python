from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.usecases.user.get_user_by_id_usecase import GetUserByIdUseCase


def test_get_user_by_id_not_found():
    mock_repository = MagicMock()
    mock_repository.get_by_id.return_value = None

    usecase = GetUserByIdUseCase(mock_repository)

    with pytest.raises(HTTPException) as exc:
        usecase.execute(99)

    assert exc.value.status_code == 404
    assert exc.value.detail == "User not found"
