"""AuthController: registro, login (entrega el JWT) y datos del usuario autenticado."""
from fastapi import APIRouter, Depends, status

from app.application.ports.input.usuario_use_cases import LoginUseCase, RegistrarUsuarioUseCase
from app.entrypoints.rest.v1.dependencies import get_auth_service
from app.entrypoints.rest.v1.dto.request import LoginRequest, RegistroRequest
from app.entrypoints.rest.v1.dto.response import (
    ErrorResponseDto, TokenResponseDto, UsuarioActualDto, UsuarioResponseDto,
)
from app.entrypoints.rest.v1.mappers.rest_mapper import RestMapper
from app.entrypoints.rest.v1.security import usuario_actual

router = APIRouter(prefix="/api/v1/auth", tags=["Autenticación"])


@router.post("/registro", response_model=UsuarioResponseDto, status_code=status.HTTP_201_CREATED,
             summary="Registro público (crea un usuario con rol USER)",
             responses={400: {"model": ErrorResponseDto}, 409: {"model": ErrorResponseDto}})
def registro(request: RegistroRequest, caso_uso: RegistrarUsuarioUseCase = Depends(get_auth_service)):
    return RestMapper.a_usuario_dto(caso_uso.registrar(RestMapper.a_registrar_command(request)))


@router.post("/login", response_model=TokenResponseDto,
             summary="Iniciar sesión: devuelve el JWT",
             responses={401: {"model": ErrorResponseDto}})
def login(request: LoginRequest, caso_uso: LoginUseCase = Depends(get_auth_service)):
    return RestMapper.a_token_dto(caso_uso.login(RestMapper.a_login_command(request)))


@router.get("/me", response_model=UsuarioActualDto, summary="Datos del usuario dueño del token",
            responses={401: {"model": ErrorResponseDto}})
def me(usuario: UsuarioActualDto = Depends(usuario_actual)):
    return usuario