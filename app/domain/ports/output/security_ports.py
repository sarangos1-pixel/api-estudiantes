"""Puertos de salida de seguridad: hash de contraseñas y tokens """
from abc import ABC, abstractmethod

from app.domain.models.usuario import Usuario


class PasswordHasherPort(ABC):
    @abstractmethod
    def hashear(self, password: str) -> str: ...

    @abstractmethod
    def verificar(self, password: str, password_hash: str) -> bool: ...


class TokenPort(ABC):
    @abstractmethod
    def crear_token(self, usuario: Usuario) -> str: ...

    @abstractmethod
    def leer_token(self, token: str) -> dict:
        """Devuelve el contenido del token o lanza CredencialesInvalidasError."""