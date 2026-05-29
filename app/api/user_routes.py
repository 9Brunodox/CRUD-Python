from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import (
    get_create_user_usecase,
    get_delete_user_usecase,
    get_get_user_by_id_usecase,
    get_list_user_usecase,
    get_update_user_usecase,
)
from app.exceptions import EmailAlreadyExistsException, UserNotFoundException
from app.schemas.user import UserCreate, UserResponse, UserUpdate
from app.usecases.user import (
    CreateUserUseCase,
    DeleteUserUseCase,
    GetUserByIdUseCase,
    ListUserUseCase,
    UpdateUserUseCase,
)

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", response_model=UserResponse)
def create_user(
    data: UserCreate,
    usecase: CreateUserUseCase = Depends(get_create_user_usecase),
):
    try:
        return usecase.execute(data)
    except EmailAlreadyExistsException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=list[UserResponse])
def list_users(
    usecase: ListUserUseCase = Depends(get_list_user_usecase),
):
    return usecase.execute()


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(
    user_id: int,
    usecase: GetUserByIdUseCase = Depends(get_get_user_by_id_usecase),
):
    try:
        return usecase.execute(user_id)
    except UserNotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    data: UserUpdate,
    usecase: UpdateUserUseCase = Depends(get_update_user_usecase),
):
    try:
        return usecase.execute(user_id, data)
    except UserNotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except EmailAlreadyExistsException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    usecase: DeleteUserUseCase = Depends(get_delete_user_usecase),
):
    try:
        usecase.execute(user_id)
        return {"message": "User deleted successfully"}
    except UserNotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
