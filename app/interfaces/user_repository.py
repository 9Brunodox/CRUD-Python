from abc import ABC, abstractmethod
from typing import Any, List, Optional

from app.schemas.user import UserCreate, UserUpdate


class IUserRepository(ABC):
    """Interface (Porta) para o repositório de usuários."""

    @abstractmethod
    def get_by_email(self, email: str) -> Optional[Any]:
        pass

    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[Any]:
        pass

    @abstractmethod
    def create_user(self, data: UserCreate) -> Any:
        pass

    @abstractmethod
    def update_user(self, user: Any, data: UserUpdate) -> Any:
        pass

    @abstractmethod
    def delete_user(self, user: Any) -> None:
        pass

    @abstractmethod
    def list_users(self) -> List[Any]:
        pass
