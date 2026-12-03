"""AuthService: registro público e inicio de sesión con JWT."""
from app.application.dto.command.usuario_commands import LoginCommand, RegistrarUsuarioCommand
from app.application.dto.response.responses import TokenResponse, UsuarioResponse
from app.application.mappers.usuario_mapper import UsuarioMapper
from app.application.ports.input.usuario_use_cases import LoginUseCase, RegistrarUsuarioUseCase
from app.domain.constants import Rol
from app.domain.exceptions import CredencialesInvalidasError, DuplicadoError
from app.domain.models.usuario import Usuario
from app.domain.ports.output.security_ports import PasswordHasherPort, TokenPort
from app.domain.ports.output.usuario_repository_port import UsuarioRepositoryPort
from app.domain.value_objects import Email, NombrePersona, PasswordPlano


class AuthService(RegistrarUsuarioUseCase, LoginUseCase):
    def __init__(self, repositorio: UsuarioRepositoryPort, hasher: PasswordHasherPort, tokens: TokenPort):
        self.repositorio = repositorio
        self.hasher = hasher
        self.tokens = tokens

    def registrar(self, command: RegistrarUsuarioCommand) -> UsuarioResponse:

        email = Email(command.email)
        if self.repositorio.buscar_por_email(email.valor):
            raise DuplicadoError(f"Ya existe un usuario con el email {email.valor}")
        usuario = Usuario(
            id=None,
            nombre=NombrePersona(command.nombre),
            email=email,
            password_hash=self.hasher.hashear(PasswordPlano(command.password).valor),
            rol=Rol.USER,
        )
        return UsuarioMapper.dominio_a_response(self.repositorio.guardar(usuario))

    def login(self, command: LoginCommand) -> TokenResponse:
        usuario = self.repositorio.buscar_por_email((command.email or "").strip().lower())
        if not usuario or not self.hasher.verificar(command.password, usuario.password_hash):
            raise CredencialesInvalidasError("Email o contraseña incorrectos")
        return TokenResponse(access_token=self.tokens.crear_token(usuario))