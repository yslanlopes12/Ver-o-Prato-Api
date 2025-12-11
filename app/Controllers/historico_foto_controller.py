from sqlalchemy.orm import Session
from app.Repositories import historico_foto_repository
from app.Schemas.historico_foto import HistoricoFotoCreate


def adicionar_foto(db: Session, data: HistoricoFotoCreate):
    return historico_foto_repository.add_foto(db, data)


def listar_fotos_usuario(db: Session, usuario_id: str):
    return historico_foto_repository.list_by_usuario(db, usuario_id)
