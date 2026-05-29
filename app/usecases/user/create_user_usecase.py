from fastapi import HTTPException, status

from app.repositories.user_repository import UserRepository
from app.interfaces.user_repository import IUserRepository
from app.schemas.user import UserCreate


class CreateUserUseCase:
    def __init__(self, repository: IUserRepository):
        self.repository = repository

    def execute(self, data: UserCreate):
        existing_user = self.repository.get_by_email(data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists",
            )

        return self.repository.create_user(data)
