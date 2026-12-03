"""UsuarioPersistenceAdapter: implementa UsuarioRepositoryPort con SQLAlchemy."""
from typing import List, Optional

from sqlalchemy.orm import Session

from app.adapters.output.persistence.sql.entities import UsuarioEntity
from app.adapters.output.persistence.sql.mapper import PersistenceMapper
from app.domain.models.usuario import Usuario
from app.domain.ports.output.usuario_repository_port import UsuarioRepositoryPort


class UsuarioPersistenceAdapter(UsuarioRepositoryPort):
    def __init__(self, session: Session):
        self.session = session

    def guardar(self, usuario: Usuario) -> Usuario:
        fila = self.session.get(UsuarioEntity, usuario.id) if usuario.id else UsuarioEntity()
        PersistenceMapper.usuario_a_entidad(usuario, fila)
        self.session.add(fila)
        self.session.commit()
        self.session.refresh(fila)
        return PersistenceMapper.usuario_a_dominio(fila)

    def buscar_por_id(self, id: int) -> Optional[Usuario]:
        fila = self.session.get(UsuarioEntity, id)
        return PersistenceMapper.usuario_a_dominio(fila) if fila else None

    def buscar_por_email(self, email: str) -> Optional[Usuario]:
        fila = self.session.query(UsuarioEntity).filter(UsuarioEntity.email == email).first()
        return PersistenceMapper.usuario_a_dominio(fila) if fila else None

    def listar(self) -> List[Usuario]:
        filas = self.session.query(UsuarioEntity).order_by(UsuarioEntity.id).all()
        return [PersistenceMapper.usuario_a_dominio(f) for f in filas]

    def eliminar(self, id: int) -> None:
        fila = self.session.get(UsuarioEntity, id)
        if fila:
            self.session.delete(fila)
            self.session.commit()