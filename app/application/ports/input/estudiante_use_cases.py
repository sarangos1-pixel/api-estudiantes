"""Puertos de entrada: las operaciones que ofrece la aplicación sobre Estudiante."""

from abc import ABC, abstractmethod
from typing import List

from app.application.dto.command.estudiante_commands import (
    ActualizarEstudianteCommand, CrearEstudianteCommand, EliminarEstudianteCommand,
)
from app.application.dto.query.queries import ListarEstudiantesQuery, ObtenerEstudianteQuery
from app.application.dto.response.responses import EstudianteResponse


class CrearEstudianteUseCase(ABC):
    @abstractmethod
    def crear(self, command: CrearEstudianteCommand) -> EstudianteResponse: ...


class ConsultarEstudianteUseCase(ABC):
    @abstractmethod
    def obtener(self, query: ObtenerEstudianteQuery) -> EstudianteResponse: ...

    @abstractmethod
    def listar(self, query: ListarEstudiantesQuery) -> List[EstudianteResponse]: ...


class ActualizarEstudianteUseCase(ABC):
    @abstractmethod
    def actualizar(self, command: ActualizarEstudianteCommand) -> EstudianteResponse: ...


class EliminarEstudianteUseCase(ABC):
    @abstractmethod
    def eliminar(self, command: EliminarEstudianteCommand) -> None: ...