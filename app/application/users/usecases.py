from typing import List
from app.domain.repositories.user_repo import IUserRepository
from app.application.users.dto import CreateUserIn, UserOut
from app.domain.entities.user import User

class CreateUser:
    def __init__(self, repo: IUserRepository) -> None:
        self.repo = repo
    def __call__(self, data: CreateUserIn) -> UserOut:
        if self.repo.get_by_identificacion(data.identificacion):
            raise ValueError("Usuario ya existe.")
        created = self.repo.create(User(id=None, **data.dict()))
        return UserOut.model_validate(created.__dict__)

class ListUsers:
    def __init__(self, repo: IUserRepository) -> None:
        self.repo = repo
    def __call__(self) -> List[UserOut]:
        return [UserOut.model_validate(u.__dict__) for u in self.repo.list_all()]
