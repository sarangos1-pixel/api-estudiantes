"""Mapper de persistencia: Dominio <-> Entidad SQL."""
from app.adapters.output.persistence.sql.entities import EstudianteEntity, UsuarioEntity
from app.domain.constants import Genero, Rol
from app.domain.models.estudiante import Estudiante
from app.domain.models.usuario import Usuario
from app.domain.value_objects import Email, FechaNacimiento, NombrePersona, Semestre, Telefono


class PersistenceMapper:
    # -- Usuario --
    @staticmethod
    def usuario_a_dominio(fila: UsuarioEntity) -> Usuario:
        return Usuario(
            id=fila.id,
            nombre=NombrePersona(fila.nombre),
            email=Email(fila.email),
            password_hash=fila.password_hash,
            rol=Rol(fila.rol),
        )

    @staticmethod
    def usuario_a_entidad(u: Usuario, fila: UsuarioEntity) -> UsuarioEntity:
        fila.nombre = u.nombre.valor
        fila.email = u.email.valor
        fila.password_hash = u.password_hash
        fila.rol = u.rol.value
        return fila

    # -- Estudiante ---
    @staticmethod
    def estudiante_a_dominio(fila: EstudianteEntity) -> Estudiante:
        return Estudiante(
            id=fila.id,
            nombre=NombrePersona(fila.nombre),
            apellido=NombrePersona(fila.apellido),
            fecha_nacimiento=FechaNacimiento(fila.fecha_nacimiento),
            semestre=Semestre(fila.semestre),
            email=Email(fila.email),
            genero=Genero(fila.genero),
            telefono=Telefono(fila.telefono),
            programa=NombrePersona(fila.programa),
            universidad=NombrePersona(fila.universidad),
        )

    @staticmethod
    def estudiante_a_entidad(e: Estudiante, fila: EstudianteEntity) -> EstudianteEntity:
        fila.nombre = e.nombre.valor
        fila.apellido = e.apellido.valor
        fila.fecha_nacimiento = e.fecha_nacimiento.valor
        fila.semestre = e.semestre.valor
        fila.email = e.email.valor
        fila.genero = e.genero.value
        fila.telefono = e.telefono.valor
        fila.programa = e.programa.valor
        fila.universidad = e.universidad.valor
        return fila