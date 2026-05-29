from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.repositories.user_repository import UserRepository
from app.usecases.user import (
    CreateUserUseCase,
    DeleteUserUseCase,
    GetUserByIdUseCase,
    ListUserUseCase,
    UpdateUserUseCase,
)


def get_user_repository(db: Session = Depends(get_db)) -> UserRepository:
    return UserRepository(db)


def get_create_user_usecase(
    repository: UserRepository = Depends(get_user_repository),
) -> CreateUserUseCase:
    return CreateUserUseCase(repository)


def get_list_user_usecase(
    repository: UserRepository = Depends(get_user_repository),
) -> ListUserUseCase:
    return ListUserUseCase(repository)


def get_get_user_by_id_usecase(
    repository: UserRepository = Depends(get_user_repository),
) -> GetUserByIdUseCase:
    return GetUserByIdUseCase(repository)


def get_update_user_usecase(
    repository: UserRepository = Depends(get_user_repository),
) -> UpdateUserUseCase:
    return UpdateUserUseCase(repository)


def get_delete_user_usecase(
    repository: UserRepository = Depends(get_user_repository),
) -> DeleteUserUseCase:
    return DeleteUserUseCase(repository)
