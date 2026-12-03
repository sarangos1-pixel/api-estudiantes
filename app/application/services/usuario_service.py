"""UsuarioService: CRUD de usuarios (lo usa el ADMIN)."""
from typing import List

from app.application.dto.command.usuario_commands import (
    ActualizarUsuarioCommand, CrearUsuarioCommand, EliminarUsuarioCommand,
)
from app.application.dto.query.queries import ListarUsuariosQuery, ObtenerUsuarioQuery
from app.application.dto.response.responses import UsuarioResponse
from app.application.mappers.usuario_mapper import UsuarioMapper
from app.application.ports.input.usuario_use_cases import GestionarUsuariosUseCase
from app.domain.exceptions import DuplicadoError, NoEncontradoError
from app.domain.models.usuario import Usuario
from app.domain.ports.output.security_ports import PasswordHasherPort
from app.domain.ports.output.usuario_repository_port import UsuarioRepositoryPort
from app.domain.value_objects import Email, NombrePersona, PasswordPlano, a_rol


class UsuarioService(GestionarUsuariosUseCase):
    def __init__(self, repositorio: UsuarioRepositoryPort, hasher: PasswordHasherPort):
        self.repositorio = repositorio
        self.hasher = hasher

    def _buscar_o_fallar(self, id: int) -> Usuario:
        usuario = self.repositorio.buscar_por_id(id)
        if not usuario:
            raise NoEncontradoError(f"Usuario {id} no encontrado")
        return usuario

    def _validar_email_unico(self, email: Email, id_actual=None) -> None:
        existente = self.repositorio.buscar_por_email(email.valor)
        if existente and existente.id != id_actual:
            raise DuplicadoError(f"Ya existe un usuario con el email {email.valor}")

    def crear(self, command: CrearUsuarioCommand) -> UsuarioResponse:
        email = Email(command.email)
        self._validar_email_unico(email)
        usuario = Usuario(
            id=None,
            nombre=NombrePersona(command.nombre),
            email=email,
            password_hash=self.hasher.hashear(PasswordPlano(command.password).valor),
            rol=a_rol(command.rol),
        )
        return UsuarioMapper.dominio_a_response(self.repositorio.guardar(usuario))

    def obtener(self, query: ObtenerUsuarioQuery) -> UsuarioResponse:
        return UsuarioMapper.dominio_a_response(self._buscar_o_fallar(query.id))

    def listar(self, query: ListarUsuariosQuery) -> List[UsuarioResponse]:
        return [UsuarioMapper.dominio_a_response(u) for u in self.repositorio.listar()]

    def actualizar(self, command: ActualizarUsuarioCommand) -> UsuarioResponse:
        u = self._buscar_o_fallar(command.id)
        if command.nombre is not None:
            u.nombre = NombrePersona(command.nombre)
        if command.email is not None:
            nuevo = Email(command.email)
            self._validar_email_unico(nuevo, id_actual=u.id)
            u.email = nuevo
        if command.password is not None:
            u.password_hash = self.hasher.hashear(PasswordPlano(command.password).valor)
        if command.rol is not None:
            u.rol = a_rol(command.rol)
        return UsuarioMapper.dominio_a_response(self.repositorio.guardar(u))

    def eliminar(self, command: EliminarUsuarioCommand) -> None:
        self._buscar_o_fallar(command.id)
        self.repositorio.eliminar(command.id)

    def crear_admin_si_no_existe(self, nombre: str, email: str, password: str) -> None:
        """Al arrancar, crea el administrador de prueba (datos tomados de variables de entorno)."""
        if not self.repositorio.buscar_por_email(Email(email).valor):
            self.crear(CrearUsuarioCommand(nombre=nombre, email=email, password=password, rol="ADMIN"))