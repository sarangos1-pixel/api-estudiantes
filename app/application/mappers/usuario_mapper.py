from app.application.dto.response.responses import UsuarioResponse
from app.domain.models.usuario import Usuario


class UsuarioMapper:
    @staticmethod
    def dominio_a_response(u: Usuario) -> UsuarioResponse:
        return UsuarioResponse(id=u.id, nombre=u.nombre.valor, email=u.email.valor, rol=u.rol.value)