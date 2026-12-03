from dataclasses import dataclass
from typing import Optional

from app.domain.constants import Rol
from app.domain.value_objects import Email, NombrePersona


@dataclass
class Usuario:
    id: Optional[int]
    nombre: NombrePersona
    email: Email
    password_hash: str
    rol: Rol = Rol.USER

    def es_admin(self) -> bool:
        return self.rol == Rol.ADMIN