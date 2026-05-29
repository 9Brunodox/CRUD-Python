class DomainException(Exception):
    pass

class EmailAlreadyExistsException(DomainException):
    def __init__(self):
        super().__init__("Email already exists")

class UserNotFoundException(DomainException):
    def __init__(self):
        super().__init__("User not found")

class NameCannotBeEmptyException(DomainException):
    def __init__(self):
        super().__init__("Name cannot be empty")

class EmailIsRequiredException(DomainException):
    def __init__(self):
        super().__init__("Email is required")

class NameIsRequiredException(DomainException):
    def __init__(self):
        super().__init__("Name is required")

