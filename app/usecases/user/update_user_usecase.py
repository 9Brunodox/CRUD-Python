from fastapi import HTTPException, status

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserUpdate


class UpdateUserUseCase:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, user_id: int, data: UserUpdate):
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        if data.email is not None:
            existing_user = self.repository.get_by_email(data.email)
            if existing_user and existing_user.user_id != user.user_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already exists",
                )

        return self.repository.update_user(user, data)
