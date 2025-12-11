from sqlalchemy.orm import Session
from app.Repositories import voto_repository
from app.Schemas.voto import VotoBase


def registrar_voto(db: Session, voto: VotoBase):
    return voto_repository.upsert_voto(db, voto)


def listar_votos_prato(db: Session, prato_id: str):
    return voto_repository.list_by_prato(db, prato_id)


def listar_votos_usuario(db: Session, usuario_id: str):
    return voto_repository.list_by_usuario(db, usuario_id)


def buscar_voto(db: Session, usuario_id: str, prato_id: str):
    return voto_repository.get_voto(db, usuario_id, prato_id)
