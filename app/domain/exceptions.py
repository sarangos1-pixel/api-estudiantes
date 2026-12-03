
class DomainError(Exception):
    """Error base del dominio."""


class NoEncontradoError(DomainError):
    """El recurso no existe"""


class DuplicadoError(DomainError):
    """Ya existe un registro con ese dato único"""


class CredencialesInvalidasError(DomainError):
    """Email, contraseña inválidos ."""


class PermisoDenegadoError(DomainError):
    """El rol del usuario no permite la operación """


class ValidacionError(DomainError):
    """Se incumple una regla del caso"""