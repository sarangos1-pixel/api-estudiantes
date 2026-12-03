"""reglas del caso Estudiante y Usuario"""
from enum import Enum


class Rol(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"


class Genero(str, Enum):
    MASCULINO = "Masculino"
    FEMENINO = "Femenino"
    OTRO = "Otro"


SEMESTRE_MIN = 1
SEMESTRE_MAX = 12
EDAD_MINIMA_ESTUDIANTE = 14
TELEFONO_MIN_DIGITOS = 7
TELEFONO_MAX_DIGITOS = 15
NOMBRE_MIN_CARACTERES = 2
NOMBRE_MAX_CARACTERES = 100
PASSWORD_MIN_CARACTERES = 6
