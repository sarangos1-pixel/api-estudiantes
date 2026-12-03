from app.application.dto.command.estudiante_commands import CrearEstudianteCommand
from app.application.dto.response.responses import EstudianteResponse
from app.domain.models.estudiante import Estudiante
from app.domain.value_objects import (
    Email, FechaNacimiento, NombrePersona, Semestre, Telefono, a_genero,
)


class EstudianteMapper:
    @staticmethod
    def command_a_dominio(cmd: CrearEstudianteCommand) -> Estudiante:
      
        return Estudiante(
            id=None,
            nombre=NombrePersona(cmd.nombre),
            apellido=NombrePersona(cmd.apellido),
            fecha_nacimiento=FechaNacimiento(cmd.fecha_nacimiento),
            semestre=Semestre(cmd.semestre),
            email=Email(cmd.email),
            genero=a_genero(cmd.genero),
            telefono=Telefono(cmd.telefono),
            programa=NombrePersona(cmd.programa),
            universidad=NombrePersona(cmd.universidad),
        )

    @staticmethod
    def dominio_a_response(e: Estudiante) -> EstudianteResponse:
        return EstudianteResponse(
            id=e.id,
            nombre=e.nombre.valor,
            apellido=e.apellido.valor,
            fecha_nacimiento=e.fecha_nacimiento.valor,
            semestre=e.semestre.valor,
            email=e.email.valor,
            genero=e.genero.value,
            telefono=e.telefono.valor,
            programa=e.programa.valor,
            universidad=e.universidad.valor,
        )