from dataclasses import dataclass
from typing import Optional

from app.domain.constants import Genero
from app.domain.value_objects import Email, FechaNacimiento, NombrePersona, Semestre, Telefono


@dataclass
class Estudiante:
    id: Optional[int]
    nombre: NombrePersona
    apellido: NombrePersona
    fecha_nacimiento: FechaNacimiento
    semestre: Semestre
    email: Email
    genero: Genero
    telefono: Telefono
    programa: NombrePersona
    universidad: NombrePersona