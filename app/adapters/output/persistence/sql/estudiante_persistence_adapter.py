"""EstudiantePersistenceAdapter: implementa EstudianteRepositoryPort con SQLAlchemy."""
from typing import List, Optional

from sqlalchemy.orm import Session

from app.adapters.output.persistence.sql.entities import EstudianteEntity
from app.adapters.output.persistence.sql.mapper import PersistenceMapper
from app.domain.models.estudiante import Estudiante
from app.domain.ports.output.estudiante_repository_port import EstudianteRepositoryPort


class EstudiantePersistenceAdapter(EstudianteRepositoryPort):
    def __init__(self, session: Session):
        self.session = session

    def guardar(self, estudiante: Estudiante) -> Estudiante:
        fila = self.session.get(EstudianteEntity, estudiante.id) if estudiante.id else EstudianteEntity()
        PersistenceMapper.estudiante_a_entidad(estudiante, fila)
        self.session.add(fila)
        self.session.commit()
        self.session.refresh(fila)
        return PersistenceMapper.estudiante_a_dominio(fila)

    def buscar_por_id(self, id: int) -> Optional[Estudiante]:
        fila = self.session.get(EstudianteEntity, id)
        return PersistenceMapper.estudiante_a_dominio(fila) if fila else None

    def buscar_por_email(self, email: str) -> Optional[Estudiante]:
        fila = self.session.query(EstudianteEntity).filter(EstudianteEntity.email == email).first()
        return PersistenceMapper.estudiante_a_dominio(fila) if fila else None

    def listar(self) -> List[Estudiante]:
        filas = self.session.query(EstudianteEntity).order_by(EstudianteEntity.id).all()
        return [PersistenceMapper.estudiante_a_dominio(f) for f in filas]

    def eliminar(self, id: int) -> None:
        fila = self.session.get(EstudianteEntity, id)
        if fila:
            self.session.delete(fila)
            self.session.commit()