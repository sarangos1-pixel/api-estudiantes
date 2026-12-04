"""DTO de request (lo que llega en el cuerpo HTTP).

Aquí solo se validan los tipo de datos. Las reglas del caso se validan en el dominio.
"""
from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class RegistroRequest(BaseModel):
    nombre: str = Field(examples=["Laura Díaz"])
    email: str = Field(examples=["laura@correo.com"])
    password: str = Field(examples=["Laura123"])


class LoginRequest(BaseModel):
    email: str = Field(examples=["tu-admin@correo.com"])
    password: str = Field(examples=["tu-contraseña"])


class UsuarioCreateRequest(BaseModel):
    nombre: str = Field(examples=["Carlos Ruiz"])
    email: str = Field(examples=["carlos@correo.com"])
    password: str = Field(examples=["Carlos123"])
    rol: str = Field(default="USER", description="ADMIN o USER", examples=["USER"])


class UsuarioUpdateRequest(BaseModel):
    nombre: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    rol: Optional[str] = Field(default=None, description="ADMIN o USER")


class EstudianteCreateRequest(BaseModel):
    nombre: str = Field(examples=["Ana"])
    apellido: str = Field(examples=["Gómez"])
    fecha_nacimiento: date = Field(description="Formato AAAA-MM-DD", examples=["2003-05-14"])
    semestre: int = Field(description="Entre 1 y 12", examples=[5])
    email: str = Field(examples=["ana.gomez@correo.com"])
    genero: str = Field(description="Masculino, Femenino u Otro", examples=["Femenino"])
    telefono: str = Field(examples=["3001234567"])
    programa: str = Field(examples=["Ingeniería de Software"])
    universidad: str = Field(examples=["Universidad Nacional"])


class EstudianteUpdateRequest(BaseModel):
    """Solo se actualizan los campos que se envíen."""
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    semestre: Optional[int] = Field(default=None, examples=[6])
    email: Optional[str] = None
    genero: Optional[str] = None
    telefono: Optional[str] = Field(default=None, examples=["3109876543"])
    programa: Optional[str] = None
    universidad: Optional[str] = None