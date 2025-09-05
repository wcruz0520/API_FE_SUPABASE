from sqlalchemy import Column, Integer, String, Boolean, DateTime, func, Index, text
from app.infrastructure.db.session import Base

class UsuarioORM(Base):
    __tablename__ = "Usuarios"
    __table_args__ = {"schema": "public"}

    id = Column(Integer, primary_key=True, index=True)
    usuario = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    identificacion = Column(String(20), nullable=False)
    tipo_identificacion = Column(String(2), nullable=False)
    razon_social = Column(String(120), nullable=False)
    nombre_comercial = Column(String(120))
    correo = Column(String(120), nullable=False)
    telefono = Column(String(20))
    activo = Column(Boolean, server_default=text("true"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    role = Column(String, nullable=False, server_default=text("C"))

Index("ix_usuarios_usuario", UsuarioORM.usuario)
