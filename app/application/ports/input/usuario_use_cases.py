"""Puertos de entrada para usuarios y autenticación."""
from abc import ABC, abstractmethod
from typing import List

from app.application.dto.command.usuario_commands import (
    ActualizarUsuarioCommand, CrearUsuarioCommand, EliminarUsuarioCommand,
    LoginCommand, RegistrarUsuarioCommand,
)
from app.application.dto.query.queries import ListarUsuariosQuery, ObtenerUsuarioQuery
from app.application.dto.response.responses import TokenResponse, UsuarioResponse


class RegistrarUsuarioUseCase(ABC):
    @abstractmethod
    def registrar(self, command: RegistrarUsuarioCommand) -> UsuarioResponse: ...


class LoginUseCase(ABC):
    @abstractmethod
    def login(self, command: LoginCommand) -> TokenResponse: ...


class GestionarUsuariosUseCase(ABC):
    @abstractmethod
    def crear(self, command: CrearUsuarioCommand) -> UsuarioResponse: ...

    @abstractmethod
    def obtener(self, query: ObtenerUsuarioQuery) -> UsuarioResponse: ...

    @abstractmethod
    def listar(self, query: ListarUsuariosQuery) -> List[UsuarioResponse]: ...

    @abstractmethod
    def actualizar(self, command: ActualizarUsuarioCommand) -> UsuarioResponse: ...

    @abstractmethod
    def eliminar(self, command: EliminarUsuarioCommand) -> None: ...