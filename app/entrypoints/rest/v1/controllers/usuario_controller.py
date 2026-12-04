from typing import List

from fastapi import APIRouter, Depends, Response, status

from app.application.dto.command.usuario_commands import EliminarUsuarioCommand
from app.application.dto.query.queries import ListarUsuariosQuery, ObtenerUsuarioQuery
from app.application.ports.input.usuario_use_cases import GestionarUsuariosUseCase
from app.entrypoints.rest.v1.dependencies import get_usuario_service
from app.entrypoints.rest.v1.dto.request import UsuarioCreateRequest, UsuarioUpdateRequest
from app.entrypoints.rest.v1.dto.response import ErrorResponseDto, UsuarioResponseDto
from app.entrypoints.rest.v1.mappers.rest_mapper import RestMapper
from app.entrypoints.rest.v1.security import solo_admin

_ERRORES = {401: {"model": ErrorResponseDto, "description": "Falta el token o es inválido"},
            403: {"model": ErrorResponseDto, "description": "Requiere rol ADMIN"}}

router = APIRouter(prefix="/api/v1/usuarios", tags=["Usuarios (solo ADMIN)"],
                   dependencies=[Depends(solo_admin)], responses=_ERRORES)


@router.post("", response_model=UsuarioResponseDto, status_code=status.HTTP_201_CREATED,
             summary="Crear usuario", responses={409: {"model": ErrorResponseDto}})
def crear(request: UsuarioCreateRequest, caso_uso: GestionarUsuariosUseCase = Depends(get_usuario_service)):
    return RestMapper.a_usuario_dto(caso_uso.crear(RestMapper.a_crear_usuario_command(request)))


@router.get("", response_model=List[UsuarioResponseDto], summary="Listar usuarios")
def listar(caso_uso: GestionarUsuariosUseCase = Depends(get_usuario_service)):
    return [RestMapper.a_usuario_dto(u) for u in caso_uso.listar(ListarUsuariosQuery())]


@router.get("/{id}", response_model=UsuarioResponseDto, summary="Consultar usuario por id",
            responses={404: {"model": ErrorResponseDto}})
def obtener(id: int, caso_uso: GestionarUsuariosUseCase = Depends(get_usuario_service)):
    return RestMapper.a_usuario_dto(caso_uso.obtener(ObtenerUsuarioQuery(id=id)))


@router.put("/{id}", response_model=UsuarioResponseDto, summary="Actualizar usuario",
            responses={404: {"model": ErrorResponseDto}})
def actualizar(id: int, request: UsuarioUpdateRequest,
               caso_uso: GestionarUsuariosUseCase = Depends(get_usuario_service)):
    return RestMapper.a_usuario_dto(caso_uso.actualizar(RestMapper.a_actualizar_usuario_command(id, request)))


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar usuario",
               responses={404: {"model": ErrorResponseDto}})
def eliminar(id: int, caso_uso: GestionarUsuariosUseCase = Depends(get_usuario_service)):
    caso_uso.eliminar(EliminarUsuarioCommand(id=id))
    return Response(status_code=status.HTTP_204_NO_CONTENT)