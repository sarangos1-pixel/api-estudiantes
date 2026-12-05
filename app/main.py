"""Arranque de la API.

Local:   python -m uvicorn app.main:app --reload
Swagger: http://127.0.0.1:8000/docs
"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import config
from app.adapters.output.persistence.sql.config import SessionLocal, crear_tablas
from app.adapters.output.persistence.sql.usuario_persistence_adapter import UsuarioPersistenceAdapter
from app.adapters.output.security.bcrypt_password_adapter import BcryptPasswordAdapter
from app.application.services.usuario_service import UsuarioService
from app.entrypoints.rest.v1.controllers import auth_controller, estudiante_controller, usuario_controller
from app.entrypoints.rest.v1.exception_handlers import registrar_manejadores

log = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(_: FastAPI):
    crear_tablas()
    # Administrador de prueba: se crea con las credenciales de las variables de entorno
    if config.ADMIN_EMAIL and config.ADMIN_PASSWORD:
        with SessionLocal() as session:
            UsuarioService(UsuarioPersistenceAdapter(session), BcryptPasswordAdapter()).crear_admin_si_no_existe(
                config.ADMIN_NOMBRE, config.ADMIN_EMAIL, config.ADMIN_PASSWORD
            )
    else:
        log.warning("ADMIN_EMAIL / ADMIN_PASSWORD no configurados: no se creó el administrador de prueba")
    yield


DESCRIPCION = """
Backend del ejercicio **Estudiante** con arquitectura hexagonal, JWT y roles.

### Cómo enviar el JWT
1. Ejecuta `POST /api/v1/auth/login` con el correo y la contraseña.
2. Copia el `access_token` de la respuesta.
3. Pulsa **Authorize** (arriba a la derecha) y pega el token.
4. Swagger enviará el header `Authorization: Bearer <token>` en cada petición.

### Roles
- **ADMIN**: CRUD completo de usuarios y estudiantes.
- **USER**: solo puede consultar estudiantes (recibe **403** en lo demás).
"""

app = FastAPI(title="API Estudiantes", description=DESCRIPCION, version="1.0.0", lifespan=lifespan)

app.include_router(auth_controller.router)
app.include_router(usuario_controller.router)
app.include_router(estudiante_controller.router)
registrar_manejadores(app)


@app.get("/", tags=["Inicio"], summary="Comprobar que la API está en línea")
def inicio():
    return {"mensaje": "API Estudiantes funcionando", "docs": "/docs"}