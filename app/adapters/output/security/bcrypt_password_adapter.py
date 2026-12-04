"""BcryptPasswordAdapter: guarda las contraseñas como hash bcrypt."""
import bcrypt

from app.domain.ports.output.security_ports import PasswordHasherPort


class BcryptPasswordAdapter(PasswordHasherPort):
    def hashear(self, password: str) -> str:
        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    def verificar(self, password: str, password_hash: str) -> bool:
        try:
            return bcrypt.checkpw((password or "").encode("utf-8"), password_hash.encode("utf-8"))
        except ValueError:
            return False