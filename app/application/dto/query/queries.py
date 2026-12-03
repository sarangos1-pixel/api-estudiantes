"""datos de entrada para operaciones de ssolo lectura"""
from dataclasses import dataclass


@dataclass(frozen=True)
class ObtenerEstudianteQuery:
    id: int


@dataclass(frozen=True)
class ListarEstudiantesQuery:
    pass


@dataclass(frozen=True)
class ObtenerUsuarioQuery:
    id: int


@dataclass(frozen=True)
class ListarUsuariosQuery:
    pass