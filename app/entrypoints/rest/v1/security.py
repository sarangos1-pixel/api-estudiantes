"""Seguridad de las rutas: aqui se valida el JWT y se aplican los permisos por rol."""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.adapters.output.security.jwt_token_adapter import JwtTokenAdapter
from app.domain.constants import Rol
from app.domain.exceptions import CredencialesInvalidasError
from app.entrypoints.rest.v1.dto.response import UsuarioActualDto

_tokens = JwtTokenAdapter()
_bearer = HTTPBearer(
    auto_error=False,
    description="Pega aquí el access_token que devuelve POST /api/v1/auth/login (sin la palabra Bearer).",
)


def usuario_actual(credenciales: HTTPAuthorizationCredentials = Depends(_bearer)) -> UsuarioActualDto:
    """1) VALIDACIÓN DEL JWT: lee el header 'Authorization: Bearer <token>' y verifica firma y expiración."""
    if credenciales is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Falta el token. Envía el header Authorization: Bearer <token>",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        datos = _tokens.leer_token(credenciales.credentials)
    except CredencialesInvalidasError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e),
                            headers={"WWW-Authenticate": "Bearer"})
    return UsuarioActualDto(id=int(datos["sub"]), email=datos["email"], rol=datos["rol"])


def solo_admin(usuario: UsuarioActualDto = Depends(usuario_actual)) -> UsuarioActualDto:
    """2) PERMISOS: solo deja pasar a usuarios con rol ADMIN, los demás reciben 403."""
    if usuario.rol != Rol.ADMIN.value:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="Permiso denegado: esta operación requiere rol ADMIN")
    return usuario