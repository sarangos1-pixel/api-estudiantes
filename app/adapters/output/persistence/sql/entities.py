"""Entidades de persistencia (filas de las tablas).."""
from sqlalchemy import Column, Date, Integer, String

from app.adapters.output.persistence.sql.config import Base


class UsuarioEntity(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    rol = Column(String(10), nullable=False)


class EstudianteEntity(Base):
    __tablename__ = "estudiantes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    semestre = Column(Integer, nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    genero = Column(String(20), nullable=False)
    telefono = Column(String(20), nullable=False)
    programa = Column(String(150), nullable=False)
    universidad = Column(String(150), nullable=False)