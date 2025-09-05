from pydantic import BaseModel, EmailStr
from typing import Optional

class CreateUserIn(BaseModel):
    usuario: str
    password_hash: str
    identificacion: str
    tipo_identificacion: str
    razon_social: str
    nombre_comercial: Optional[str] = None
    correo: EmailStr
    telefono: Optional[str] = None
    activo: bool = True
    role: str = "C"

class UserOut(BaseModel):
    id: int
    usuario: str
    identificacion: str
    tipo_identificacion: str
    razon_social: str
    nombre_comercial: Optional[str] = None
    correo: EmailStr
    telefono: Optional[str] = None
    activo: bool
    role: str
    class Config:
        from_attributes = True
