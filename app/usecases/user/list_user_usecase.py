from app.repositories.user_repository import UserRepository


class ListUserUseCase:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self):
        return self.repository.list_users()
