"""Mapper REST: Request HTTP -> Command/Query y Response de aplicación -> DTO HTTP."""
from dataclasses import asdict

from app.application.dto.command.estudiante_commands import (
    ActualizarEstudianteCommand, CrearEstudianteCommand,
)
from app.application.dto.command.usuario_commands import (
    ActualizarUsuarioCommand, CrearUsuarioCommand, LoginCommand, RegistrarUsuarioCommand,
)
from app.application.dto.response.responses import EstudianteResponse, TokenResponse, UsuarioResponse
from app.entrypoints.rest.v1.dto.request import (
    EstudianteCreateRequest, EstudianteUpdateRequest, LoginRequest,
    RegistroRequest, UsuarioCreateRequest, UsuarioUpdateRequest,
)
from app.entrypoints.rest.v1.dto.response import (
    EstudianteResponseDto, TokenResponseDto, UsuarioResponseDto,
)


class RestMapper:
    # -- Request -> Command --
    @staticmethod
    def a_registrar_command(r: RegistroRequest) -> RegistrarUsuarioCommand:
        return RegistrarUsuarioCommand(**r.model_dump())

    @staticmethod
    def a_login_command(r: LoginRequest) -> LoginCommand:
        return LoginCommand(**r.model_dump())

    @staticmethod
    def a_crear_usuario_command(r: UsuarioCreateRequest) -> CrearUsuarioCommand:
        return CrearUsuarioCommand(**r.model_dump())

    @staticmethod
    def a_actualizar_usuario_command(id: int, r: UsuarioUpdateRequest) -> ActualizarUsuarioCommand:
        return ActualizarUsuarioCommand(id=id, **r.model_dump(exclude_unset=True))

    @staticmethod
    def a_crear_estudiante_command(r: EstudianteCreateRequest) -> CrearEstudianteCommand:
        return CrearEstudianteCommand(**r.model_dump())

    @staticmethod
    def a_actualizar_estudiante_command(id: int, r: EstudianteUpdateRequest) -> ActualizarEstudianteCommand:
        return ActualizarEstudianteCommand(id=id, **r.model_dump(exclude_unset=True))

    # -- Response de aplicación -> DTO HTTP --
    @staticmethod
    def a_estudiante_dto(r: EstudianteResponse) -> EstudianteResponseDto:
        return EstudianteResponseDto(**asdict(r))

    @staticmethod
    def a_usuario_dto(r: UsuarioResponse) -> UsuarioResponseDto:
        return UsuarioResponseDto(**asdict(r))

    @staticmethod
    def a_token_dto(r: TokenResponse) -> TokenResponseDto:
        return TokenResponseDto(**asdict(r))