from fastapi import APIRouter, HTTPException, Depends, Header
from app.application.users.dto import CreateUserIn, UserOut
from app.application.users.usecases import CreateUser, ListUsers
from app.interfaces.api.deps import get_user_repo
from app.domain.repositories.user_repo import IUserRepository
from app.application.users.policies import ensure_admin, PermissionError

router = APIRouter(prefix="/usuarios", tags=["usuarios"])

@router.post("", response_model=UserOut, status_code=201)
def create_user(payload: CreateUserIn, repo: IUserRepository = Depends(get_user_repo)):
    try:
        return CreateUser(repo)(payload)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.get("", response_model=list[UserOut])
def list_users(
    role: str = Header(...),
    repo: IUserRepository = Depends(get_user_repo),
):
    try:
        ensure_admin(role)
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))
    return ListUsers(repo)()
