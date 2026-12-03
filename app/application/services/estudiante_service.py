"""EstudianteService: implementa los casos de uso de Estudiante."""
from typing import List

from app.application.dto.command.estudiante_commands import (
    ActualizarEstudianteCommand, CrearEstudianteCommand, EliminarEstudianteCommand,
)
from app.application.dto.query.queries import ListarEstudiantesQuery, ObtenerEstudianteQuery
from app.application.dto.response.responses import EstudianteResponse
from app.application.mappers.estudiante_mapper import EstudianteMapper
from app.application.ports.input.estudiante_use_cases import (
    ActualizarEstudianteUseCase, ConsultarEstudianteUseCase,
    CrearEstudianteUseCase, EliminarEstudianteUseCase,
)
from app.domain.exceptions import DuplicadoError, NoEncontradoError
from app.domain.models.estudiante import Estudiante
from app.domain.ports.output.estudiante_repository_port import EstudianteRepositoryPort
from app.domain.value_objects import (
    Email, FechaNacimiento, NombrePersona, Semestre, Telefono, a_genero,
)


class EstudianteService(
    CrearEstudianteUseCase, ConsultarEstudianteUseCase,
    ActualizarEstudianteUseCase, EliminarEstudianteUseCase,
):
    def __init__(self, repositorio: EstudianteRepositoryPort):
        self.repositorio = repositorio  # puerto de salida (no sabe qué BD hay detrás)

    # --helpers --
    def _buscar_o_fallar(self, id: int) -> Estudiante:
        estudiante = self.repositorio.buscar_por_id(id)
        if not estudiante:
            raise NoEncontradoError(f"Estudiante {id} no encontrado")
        return estudiante

    def _validar_email_unico(self, email: Email, id_actual=None) -> None:
        existente = self.repositorio.buscar_por_email(email.valor)
        if existente and existente.id != id_actual:
            raise DuplicadoError(f"Ya existe un estudiante con el email {email.valor}")

    # -- casos de uso --
    def crear(self, command: CrearEstudianteCommand) -> EstudianteResponse:
        estudiante = EstudianteMapper.command_a_dominio(command)
        self._validar_email_unico(estudiante.email)
        guardado = self.repositorio.guardar(estudiante)
        return EstudianteMapper.dominio_a_response(guardado)

    def obtener(self, query: ObtenerEstudianteQuery) -> EstudianteResponse:
        return EstudianteMapper.dominio_a_response(self._buscar_o_fallar(query.id))

    def listar(self, query: ListarEstudiantesQuery) -> List[EstudianteResponse]:
        return [EstudianteMapper.dominio_a_response(e) for e in self.repositorio.listar()]

    def actualizar(self, command: ActualizarEstudianteCommand) -> EstudianteResponse:
        e = self._buscar_o_fallar(command.id)
        if command.nombre is not None:
            e.nombre = NombrePersona(command.nombre)
        if command.apellido is not None:
            e.apellido = NombrePersona(command.apellido)
        if command.fecha_nacimiento is not None:
            e.fecha_nacimiento = FechaNacimiento(command.fecha_nacimiento)
        if command.semestre is not None:
            e.semestre = Semestre(command.semestre)
        if command.email is not None:
            nuevo = Email(command.email)
            self._validar_email_unico(nuevo, id_actual=e.id)
            e.email = nuevo
        if command.genero is not None:
            e.genero = a_genero(command.genero)
        if command.telefono is not None:
            e.telefono = Telefono(command.telefono)
        if command.programa is not None:
            e.programa = NombrePersona(command.programa)
        if command.universidad is not None:
            e.universidad = NombrePersona(command.universidad)
        return EstudianteMapper.dominio_a_response(self.repositorio.guardar(e))

    def eliminar(self, command: EliminarEstudianteCommand) -> None:
        self._buscar_o_fallar(command.id)
        self.repositorio.eliminar(command.id)