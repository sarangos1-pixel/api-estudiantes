"""lo que devuelven los casos de uso (tipos simples, sin Value Objects)."""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class EstudianteResponse:
    id: int
    nombre: str
    apellido: str
    fecha_nacimiento: date
    semestre: int
    email: str
    genero: str
    telefono: str
    programa: str
    universidad: str


@dataclass(frozen=True)
class UsuarioResponse:
    id: int
    nombre: str
    email: str
    rol: str  # el password_hash NUNCA sale de la aplicación


@dataclass(frozen=True)
class TokenResponse:
    access_token: str
    token_type: str = "bearer"