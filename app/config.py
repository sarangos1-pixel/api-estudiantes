
import os

from dotenv import load_dotenv

load_dotenv()


def _database_url() -> str:
    # Sin DATABASE_URL usa un archivo SQLite local: no hay que instalar ninguna BD.
    url = os.getenv("DATABASE_URL", "sqlite:///./estudiantes.db")
    # Algunos proveedores entregan "postgres://", pero SQLAlchemy exige "postgresql://"
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    return url


DATABASE_URL = _database_url()

JWT_SECRET = os.getenv("JWT_SECRET", "solo-para-desarrollo-local")
JWT_ALGORITHM = "HS256"
JWT_EXPIRA_MINUTOS = int(os.getenv("JWT_EXPIRA_MINUTOS", "60"))

# Administrador de prueba: sin valores por defecto para no publicar credenciales.
ADMIN_NOMBRE = os.getenv("ADMIN_NOMBRE", "Administrador")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
