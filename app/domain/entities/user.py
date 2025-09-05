from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    id: Optional[int]
    usuario: str
    password_hash: str
    identificacion: str
    tipo_identificacion: str
    razon_social: str
    nombre_comercial: Optional[str]
    correo: str
    telefono: Optional[str]
    activo: bool
    role: str
