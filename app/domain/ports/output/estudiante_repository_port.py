"""Puerto de salida: lo que el dominio necesita para guardar/consultar estudiantes."""
from abc import ABC, abstractmethod
from typing import List, Optional

from app.domain.models.estudiante import Estudiante


class EstudianteRepositoryPort(ABC):
    @abstractmethod
    def guardar(self, estudiante: Estudiante) -> Estudiante: ...

    @abstractmethod
    def buscar_por_id(self, id: int) -> Optional[Estudiante]: ...

    @abstractmethod
    def buscar_por_email(self, email: str) -> Optional[Estudiante]: ...

    @abstractmethod
    def listar(self) -> List[Estudiante]: ...

    @abstractmethod
    def eliminar(self, id: int) -> None: ...