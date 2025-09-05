from typing import Generator
from sqlalchemy.orm import Session
from fastapi import Depends
from app.infrastructure.db.session import get_db
from app.infrastructure.repositories.user_repo_sqlalchemy import UserRepositorySQLAlchemy

def get_user_repo(db: Session = Depends(get_db)) -> Generator:
    yield UserRepositorySQLAlchemy(db)
