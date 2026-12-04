"""DTO de response (lo que se devuelve en JSON). Swagger los usa para documentar."""
from datetime import date

from pydantic import BaseModel


class EstudianteResponseDto(BaseModel):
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


class UsuarioResponseDto(BaseModel):
    id: int
    nombre: str
    email: str
    rol: str


class TokenResponseDto(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UsuarioActualDto(BaseModel):
    id: int
    email: str
    rol: str


class ErrorResponseDto(BaseModel):
    detail: str