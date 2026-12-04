"""crea y valida los JSON Web Tokens con PyJWT."""
from datetime import datetime, timedelta, timezone

import jwt

from app.config import JWT_ALGORITHM, JWT_EXPIRA_MINUTOS, JWT_SECRET
from app.domain.exceptions import CredencialesInvalidasError
from app.domain.models.usuario import Usuario
from app.domain.ports.output.security_ports import TokenPort


class JwtTokenAdapter(TokenPort):
    def crear_token(self, usuario: Usuario) -> str:
        payload = {
            "sub": str(usuario.id),
            "email": usuario.email.valor,
            "rol": usuario.rol.value,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=JWT_EXPIRA_MINUTOS),
        }
        return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

    def leer_token(self, token: str) -> dict:
        try:
            return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        except jwt.ExpiredSignatureError:
            raise CredencialesInvalidasError("El token expiró, inicia sesión de nuevo")
        except jwt.InvalidTokenError:
            raise CredencialesInvalidasError("Token inválido")