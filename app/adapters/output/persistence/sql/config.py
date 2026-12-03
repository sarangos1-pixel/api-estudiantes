"""Configuración de la conexión SQL . PostgreSQL en la nube, SQLite en local."""
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import DATABASE_URL

_connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=_connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()


def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


def crear_tablas() -> None:
    from app.adapters.output.persistence.sql import entities  # noqa: F401 (registra las tablas)
    Base.metadata.create_all(bind=engine)