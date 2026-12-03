import re
from dataclasses import dataclass
from datetime import date

from app.common.utils import limpiar_texto, normalizar_email, solo_digitos
from app.domain import constants as C
from app.domain.exceptions import ValidacionError

_EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True)
class Email:
    valor: str

    def __post_init__(self):
        limpio = normalizar_email(self.valor)
        if not _EMAIL_REGEX.match(limpio):
            raise ValidacionError(f"Email inválido: '{self.valor}'")
        object.__setattr__(self, "valor", limpio)


@dataclass(frozen=True)
class NombrePersona:
    valor: str

    def __post_init__(self):
        limpio = limpiar_texto(self.valor)
        if not C.NOMBRE_MIN_CARACTERES <= len(limpio) <= C.NOMBRE_MAX_CARACTERES:
            raise ValidacionError(
                f"El nombre debe tener entre {C.NOMBRE_MIN_CARACTERES} y {C.NOMBRE_MAX_CARACTERES} caracteres"
            )
        object.__setattr__(self, "valor", limpio)


@dataclass(frozen=True)
class Semestre:
    valor: int

    def __post_init__(self):
        if not C.SEMESTRE_MIN <= int(self.valor) <= C.SEMESTRE_MAX:
            raise ValidacionError(f"El semestre debe estar entre {C.SEMESTRE_MIN} y {C.SEMESTRE_MAX}")


@dataclass(frozen=True)
class Telefono:
    valor: str

    def __post_init__(self):
        digitos = solo_digitos(self.valor)
        if not C.TELEFONO_MIN_DIGITOS <= len(digitos) <= C.TELEFONO_MAX_DIGITOS:
            raise ValidacionError(
                f"El teléfono debe tener entre {C.TELEFONO_MIN_DIGITOS} y {C.TELEFONO_MAX_DIGITOS} dígitos"
            )
        object.__setattr__(self, "valor", digitos)


@dataclass(frozen=True)
class FechaNacimiento:
    valor: date

    def __post_init__(self):
        hoy = date.today()
        if self.valor >= hoy:
            raise ValidacionError("La fecha de nacimiento debe ser anterior a hoy")
        edad = hoy.year - self.valor.year - ((hoy.month, hoy.day) < (self.valor.month, self.valor.day))
        if edad < C.EDAD_MINIMA_ESTUDIANTE:
            raise ValidacionError(f"El estudiante debe tener al menos {C.EDAD_MINIMA_ESTUDIANTE} años")


@dataclass(frozen=True)
class PasswordPlano:
    """Contraseña antes de hashearse. Nunca se guarda ni se devuelve."""
    valor: str

    def __post_init__(self):
        if len(self.valor or "") < C.PASSWORD_MIN_CARACTERES:
            raise ValidacionError(f"La contraseña debe tener al menos {C.PASSWORD_MIN_CARACTERES} caracteres")

    def __repr__(self):  # evita que aparezca en logs
        return "PasswordPlano(****)"


def a_genero(valor: str) -> C.Genero:
    try:
        return C.Genero(valor)
    except ValueError:
        opciones = ", ".join(g.value for g in C.Genero)
        raise ValidacionError(f"Género inválido. Opciones: {opciones}")


def a_rol(valor: str) -> C.Rol:
    try:
        return C.Rol(valor)
    except ValueError:
        raise ValidacionError("Rol inválido. Opciones: ADMIN, USER")