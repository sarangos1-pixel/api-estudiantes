"""Pruebas del dominio y la aplicación con adaptadores en memoria.

el negocio se prueba sin base de datos ni FastAPI, solo cambiando el adaptador del puerto.

Ejecutar:  python -m pytest -q     (o:  python tests/test_servicios.py)
"""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.application.dto.command.estudiante_commands import (
    ActualizarEstudianteCommand, CrearEstudianteCommand, EliminarEstudianteCommand,
)
from app.application.dto.command.usuario_commands import (
    ActualizarUsuarioCommand, CrearUsuarioCommand, EliminarUsuarioCommand,
    LoginCommand, RegistrarUsuarioCommand,
)
from app.application.dto.query.queries import (
    ListarEstudiantesQuery, ListarUsuariosQuery, ObtenerEstudianteQuery, ObtenerUsuarioQuery,
)
from app.application.services.auth_service import AuthService
from app.application.services.estudiante_service import EstudianteService
from app.application.services.usuario_service import UsuarioService
from app.domain.exceptions import (
    CredencialesInvalidasError, DuplicadoError, NoEncontradoError, ValidacionError,
)
from app.domain.ports.output.estudiante_repository_port import EstudianteRepositoryPort
from app.domain.ports.output.security_ports import PasswordHasherPort, TokenPort
from app.domain.ports.output.usuario_repository_port import UsuarioRepositoryPort
from app.domain.value_objects import Email, FechaNacimiento, Semestre, Telefono


# --Adaptadores falsos (en memoria) --
class _RepoMemoria:
    def __init__(self):
        self.datos, self.siguiente = {}, 1

    def guardar(self, obj):
        if obj.id is None:
            obj.id, self.siguiente = self.siguiente, self.siguiente + 1
        self.datos[obj.id] = obj
        return obj

    def buscar_por_id(self, id):
        return self.datos.get(id)

    def buscar_por_email(self, email):
        return next((o for o in self.datos.values() if o.email.valor == email), None)

    def listar(self):
        return list(self.datos.values())

    def eliminar(self, id):
        self.datos.pop(id, None)


class UsuarioRepoMemoria(_RepoMemoria, UsuarioRepositoryPort):
    pass


class EstudianteRepoMemoria(_RepoMemoria, EstudianteRepositoryPort):
    pass


class HasherFalso(PasswordHasherPort):
    def hashear(self, password):
        return "hash:" + password

    def verificar(self, password, password_hash):
        return password_hash == "hash:" + password


class TokenFalso(TokenPort):
    def crear_token(self, usuario):
        return f"token-{usuario.id}-{usuario.rol.value}"

    def leer_token(self, token):
        return {}


def _esperar_error(tipo, funcion, *args):
    try:
        funcion(*args)
    except tipo:
        return
    raise AssertionError(f"Se esperaba {tipo.__name__}")


def _cmd_estudiante(**cambios):
    datos = dict(
        nombre="Ana", apellido="Gómez", fecha_nacimiento=date(2003, 5, 14), semestre=5,
        email="Ana@Correo.com", genero="Femenino", telefono="300 123 4567",
        programa="Ingeniería de Software", universidad="Universidad Nacional",
    )
    datos.update(cambios)
    return CrearEstudianteCommand(**datos)


# -- Value Objects --
def test_value_objects():
    assert Email(" Ana@Correo.COM ").valor == "ana@correo.com"
    assert Telefono("300-123 4567").valor == "3001234567"
    _esperar_error(ValidacionError, Email, "sin-arroba")
    _esperar_error(ValidacionError, Semestre, 0)
    _esperar_error(ValidacionError, Semestre, 13)
    _esperar_error(ValidacionError, Telefono, "123")
    _esperar_error(ValidacionError, FechaNacimiento, date(2999, 1, 1))
    _esperar_error(ValidacionError, FechaNacimiento, date(date.today().year - 5, 1, 1))


# -- Auth --
def test_registro_y_login():
    auth = AuthService(UsuarioRepoMemoria(), HasherFalso(), TokenFalso())
    u = auth.registrar(RegistrarUsuarioCommand("Juan", "juan@correo.com", "Clave123"))
    assert u.id == 1 and u.rol == "USER" and not hasattr(u, "password_hash")
    assert auth.login(LoginCommand("JUAN@correo.com", "Clave123")).access_token == "token-1-USER"
    _esperar_error(CredencialesInvalidasError, auth.login, LoginCommand("juan@correo.com", "mala"))
    _esperar_error(CredencialesInvalidasError, auth.login, LoginCommand("no@correo.com", "x"))
    _esperar_error(DuplicadoError, auth.registrar, RegistrarUsuarioCommand("Otro", "juan@correo.com", "Clave123"))
    _esperar_error(ValidacionError, auth.registrar, RegistrarUsuarioCommand("Otro", "otro@correo.com", "123"))


# -- Usuario --
def test_crud_usuario():
    s = UsuarioService(UsuarioRepoMemoria(), HasherFalso())
    s.crear_admin_si_no_existe("Admin", "admin@prueba.com", "Secreta123")
    s.crear_admin_si_no_existe("Admin", "admin@prueba.com", "Secreta123")  # no duplica
    assert len(s.listar(ListarUsuariosQuery())) == 1
    assert s.obtener(ObtenerUsuarioQuery(1)).rol == "ADMIN"

    u = s.crear(CrearUsuarioCommand("Pepe", "pepe@correo.com", "123456", "USER"))
    u = s.actualizar(ActualizarUsuarioCommand(u.id, nombre="Pepe Pérez", rol="ADMIN"))
    assert u.nombre == "Pepe Pérez" and u.rol == "ADMIN"
    _esperar_error(DuplicadoError, s.actualizar, ActualizarUsuarioCommand(u.id, email="admin@prueba.com"))
    _esperar_error(ValidacionError, s.actualizar, ActualizarUsuarioCommand(u.id, rol="JEFE"))

    s.eliminar(EliminarUsuarioCommand(u.id))
    _esperar_error(NoEncontradoError, s.obtener, ObtenerUsuarioQuery(u.id))
    _esperar_error(NoEncontradoError, s.eliminar, EliminarUsuarioCommand(999))


# -- Estudiante --
def test_crud_estudiante():
    s = EstudianteService(EstudianteRepoMemoria())
    e = s.crear(_cmd_estudiante())
    assert e.id == 1 and e.email == "ana@correo.com" and e.telefono == "3001234567"
    _esperar_error(DuplicadoError, s.crear, _cmd_estudiante(email="ana@correo.com"))

    e = s.actualizar(ActualizarEstudianteCommand(1, semestre=6, programa="Sistemas"))
    assert e.semestre == 6 and e.programa == "Sistemas" and e.apellido == "Gómez"
    assert len(s.listar(ListarEstudiantesQuery())) == 1

    s.eliminar(EliminarEstudianteCommand(1))
    _esperar_error(NoEncontradoError, s.obtener, ObtenerEstudianteQuery(1))


def test_reglas_estudiante():
    s = EstudianteService(EstudianteRepoMemoria())
    _esperar_error(ValidacionError, s.crear, _cmd_estudiante(semestre=13))
    _esperar_error(ValidacionError, s.crear, _cmd_estudiante(genero="X"))
    _esperar_error(ValidacionError, s.crear, _cmd_estudiante(fecha_nacimiento=date(2999, 1, 1)))
    s.crear(_cmd_estudiante())
    _esperar_error(ValidacionError, s.actualizar, ActualizarEstudianteCommand(1, semestre=0))
    assert s.obtener(ObtenerEstudianteQuery(1)).semestre == 5  # no cambió


if __name__ == "__main__":
    for nombre, prueba in list(globals().items()):
        if nombre.startswith("test_"):
            prueba()
            print("OK ", nombre)
    print("Todas las pruebas pasaron")