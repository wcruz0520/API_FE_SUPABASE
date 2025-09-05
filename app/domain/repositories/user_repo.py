from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.entities.user import User

class IUserRepository(ABC):
    @abstractmethod
    def get_by_identificacion(self, ident: str) -> Optional[User]: ...
    @abstractmethod
    def create(self, user: User) -> User: ...
    @abstractmethod
    def list_all(self) -> List[User]: ...
