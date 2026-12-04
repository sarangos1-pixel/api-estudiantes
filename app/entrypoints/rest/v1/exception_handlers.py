"""Traduce las excepciones del dominio a respuestas HTTP con su código."""
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.domain.exceptions import (
    CredencialesInvalidasError, DomainError, DuplicadoError,
    NoEncontradoError, PermisoDenegadoError, ValidacionError,
)

_CODIGOS = {
    ValidacionError: status.HTTP_400_BAD_REQUEST,
    CredencialesInvalidasError: status.HTTP_401_UNAUTHORIZED,
    PermisoDenegadoError: status.HTTP_403_FORBIDDEN,
    NoEncontradoError: status.HTTP_404_NOT_FOUND,
    DuplicadoError: status.HTTP_409_CONFLICT,
}


def registrar_manejadores(app: FastAPI) -> None:
    @app.exception_handler(DomainError)
    async def manejar_error_dominio(_: Request, exc: DomainError):
        codigo = _CODIGOS.get(type(exc), status.HTTP_400_BAD_REQUEST)
        return JSONResponse(status_code=codigo, content={"detail": str(exc)})