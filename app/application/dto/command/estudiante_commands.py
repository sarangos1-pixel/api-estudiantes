"""datos de entrada para operaciones que cambian el estado."""
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass(frozen=True)
class CrearEstudianteCommand:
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
class ActualizarEstudianteCommand:
    id: int
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    semestre: Optional[int] = None
    email: Optional[str] = None
    genero: Optional[str] = None
    telefono: Optional[str] = None
    programa: Optional[str] = None
    universidad: Optional[str] = None


@dataclass(frozen=True)
class EliminarEstudianteCommand:
    id: int