"""Inyección de dependencias: aquí se conecta cada puerto con su adaptador."""
from fastapi import Depends
from sqlalchemy.orm import Session

from app.adapters.output.persistence.sql.config import get_session
from app.adapters.output.persistence.sql.estudiante_persistence_adapter import EstudiantePersistenceAdapter
from app.adapters.output.persistence.sql.usuario_persistence_adapter import UsuarioPersistenceAdapter
from app.adapters.output.security.bcrypt_password_adapter import BcryptPasswordAdapter
from app.adapters.output.security.jwt_token_adapter import JwtTokenAdapter
from app.application.services.auth_service import AuthService
from app.application.services.estudiante_service import EstudianteService
from app.application.services.usuario_service import UsuarioService

_hasher = BcryptPasswordAdapter()
_tokens = JwtTokenAdapter()


def get_auth_service(session: Session = Depends(get_session)) -> AuthService:
    return AuthService(UsuarioPersistenceAdapter(session), _hasher, _tokens)


def get_usuario_service(session: Session = Depends(get_session)) -> UsuarioService:
    return UsuarioService(UsuarioPersistenceAdapter(session), _hasher)


def get_estudiante_service(session: Session = Depends(get_session)) -> EstudianteService:
    return EstudianteService(EstudiantePersistenceAdapter(session))