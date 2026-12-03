"""Puerto de salida: lo que el dominio necesita para guardar/consultar usuarios."""
from abc import ABC, abstractmethod
from typing import List, Optional

from app.domain.models.usuario import Usuario


class UsuarioRepositoryPort(ABC):
    @abstractmethod
    def guardar(self, usuario: Usuario) -> Usuario: ...

    @abstractmethod
    def buscar_por_id(self, id: int) -> Optional[Usuario]: ...

    @abstractmethod
    def buscar_por_email(self, email: str) -> Optional[Usuario]: ...

    @abstractmethod
    def listar(self) -> List[Usuario]: ...

    @abstractmethod
    def eliminar(self, id: int) -> None: ...