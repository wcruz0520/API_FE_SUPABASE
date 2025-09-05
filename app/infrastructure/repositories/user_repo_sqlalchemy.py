from typing import List, Optional
from sqlalchemy.orm import Session
from app.domain.entities.user import User
from app.domain.repositories.user_repo import IUserRepository
from app.infrastructure.db.orm_models import UsuarioORM

def _to_entity(row: UsuarioORM) -> User:
    return User(
        id=row.id, usuario=row.usuario, password_hash=row.password_hash,
        identificacion=row.identificacion, tipo_identificacion=row.tipo_identificacion,
        razon_social=row.razon_social, nombre_comercial=row.nombre_comercial,
        correo=row.correo, telefono=row.telefono, activo=row.activo, role=row.role
    )

class UserRepositorySQLAlchemy(IUserRepository):
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_identificacion(self, ident: str) -> Optional[User]:
        row = self.db.query(UsuarioORM).filter(UsuarioORM.identificacion == ident).first()
        return _to_entity(row) if row else None

    def create(self, user: User) -> User:
        row = UsuarioORM(**user.__dict__)
        self.db.add(row)
        self.db.commit()
        self.db.refresh(row)
        return _to_entity(row)

    def list_all(self) -> List[User]:
        return [_to_entity(r) for r in self.db.query(UsuarioORM).order_by(UsuarioORM.identificacion).all()]
