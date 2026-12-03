"""Commands de usuarios y autenticación."""
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class RegistrarUsuarioCommand:
    nombre: str
    email: str
    password: str


@dataclass(frozen=True)
class LoginCommand:
    email: str
    password: str


@dataclass(frozen=True)
class CrearUsuarioCommand:
    nombre: str
    email: str
    password: str
    rol: str = "USER"


@dataclass(frozen=True)
class ActualizarUsuarioCommand:
    id: int
    nombre: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    rol: Optional[str] = None


@dataclass(frozen=True)
class EliminarUsuarioCommand:
    id: int