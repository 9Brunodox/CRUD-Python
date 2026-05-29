from app.exceptions import EmailAlreadyExistsException, EmailIsRequiredException, NameCannotBeEmptyException, UserNotFoundException, NameIsRequiredException


from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate

class UserUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
    
    def create_user(self, data: UserCreate):
        if data.name is None:
            raise NameIsRequiredException()
        
        if data.email is None:
            raise EmailIsRequiredException()
        else:
            existing_user = self.user_repository.get_by_email(data.email)

            if existing_user:
                raise EmailAlreadyExistsException()
        
        return self.user_repository.create_user(data)

    def list_users(self):
        return self.user_repository.get_all()
    
    def get_user_by_id(self, user_id: int):
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundException()
        return user
    
    def get_by_email(self, email: str):
        user = self.user_repository.get_by_email(email)
        if not user:
            raise EmailAlreadyExistsException()
        return user

    def update_user(self, user_id: int, data: UserUpdate):
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundException()
        
        if data.name is not None and data.name == "":
            raise NameCannotBeEmptyException()
        
        if data.email is not None:
            existing_user = self.user_repository.get_by_email(data.email)

            if existing_user and existing_user.user_id != user_id:
                raise EmailAlreadyExistsException()

        return self.user_repository.update_user(user, data)
    
    def delete_user(self, user_id: int):
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundException()
        self.user_repository.delete_user(user)
        return {"message": "User deleted successfully"}