"""EstudianteController: CRUD de Estudiante (ejercicio n.º 1).

Permisos:
-Consultar (GET por id y listado): cualquier usuario autenticado (USER o ADMIN).
-Crear, actualizar y eliminar: solo ADMIN.
"""
from typing import List

from fastapi import APIRouter, Depends, Response, status

from app.application.dto.command.estudiante_commands import EliminarEstudianteCommand
from app.application.dto.query.queries import ListarEstudiantesQuery, ObtenerEstudianteQuery
from app.application.ports.input.estudiante_use_cases import (
    ActualizarEstudianteUseCase, ConsultarEstudianteUseCase,
    CrearEstudianteUseCase, EliminarEstudianteUseCase,
)
from app.entrypoints.rest.v1.dependencies import get_estudiante_service
from app.entrypoints.rest.v1.dto.request import EstudianteCreateRequest, EstudianteUpdateRequest
from app.entrypoints.rest.v1.dto.response import ErrorResponseDto, EstudianteResponseDto
from app.entrypoints.rest.v1.mappers.rest_mapper import RestMapper
from app.entrypoints.rest.v1.security import solo_admin, usuario_actual

_401 = {401: {"model": ErrorResponseDto, "description": "Falta el token o es inválido"}}
_403 = {403: {"model": ErrorResponseDto, "description": "Requiere rol ADMIN"}}
_404 = {404: {"model": ErrorResponseDto}}
_400 = {400: {"model": ErrorResponseDto, "description": "Se incumple una regla del caso"}}
_409 = {409: {"model": ErrorResponseDto, "description": "Email ya registrado"}}

router = APIRouter(prefix="/api/v1/estudiantes", tags=["Estudiantes"])


@router.post("", response_model=EstudianteResponseDto, status_code=status.HTTP_201_CREATED,
             dependencies=[Depends(solo_admin)], summary="Crear estudiante (ADMIN)",
             responses={**_400, **_401, **_403, **_409})
def crear(request: EstudianteCreateRequest,
          caso_uso: CrearEstudianteUseCase = Depends(get_estudiante_service)):
    respuesta = caso_uso.crear(RestMapper.a_crear_estudiante_command(request))
    return RestMapper.a_estudiante_dto(respuesta)


@router.get("", response_model=List[EstudianteResponseDto], dependencies=[Depends(usuario_actual)],
            summary="Listar estudiantes (USER o ADMIN)", responses=_401)
def listar(caso_uso: ConsultarEstudianteUseCase = Depends(get_estudiante_service)):
    return [RestMapper.a_estudiante_dto(e) for e in caso_uso.listar(ListarEstudiantesQuery())]


@router.get("/{id}", response_model=EstudianteResponseDto, dependencies=[Depends(usuario_actual)],
            summary="Consultar estudiante por id (USER o ADMIN)", responses={**_401, **_404})
def obtener(id: int, caso_uso: ConsultarEstudianteUseCase = Depends(get_estudiante_service)):
    return RestMapper.a_estudiante_dto(caso_uso.obtener(ObtenerEstudianteQuery(id=id)))


@router.put("/{id}", response_model=EstudianteResponseDto, dependencies=[Depends(solo_admin)],
            summary="Actualizar estudiante (ADMIN)", responses={**_400, **_401, **_403, **_404, **_409})
def actualizar(id: int, request: EstudianteUpdateRequest,
               caso_uso: ActualizarEstudianteUseCase = Depends(get_estudiante_service)):
    respuesta = caso_uso.actualizar(RestMapper.a_actualizar_estudiante_command(id, request))
    return RestMapper.a_estudiante_dto(respuesta)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(solo_admin)],
               summary="Eliminar estudiante (ADMIN)", responses={**_401, **_403, **_404})
def eliminar(id: int, caso_uso: EliminarEstudianteUseCase = Depends(get_estudiante_service)):
    caso_uso.eliminar(EliminarEstudianteCommand(id=id))
    return Response(status_code=status.HTTP_204_NO_CONTENT)