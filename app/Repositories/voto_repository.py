from sqlalchemy.orm import Session
from app.Models.voto import Voto
from app.Schemas.voto import VotoBase
from typing import List, Optional


def upsert_voto(db: Session, voto: VotoBase) -> Voto:
    existing = (
        db.query(Voto)
        .filter(Voto.usuario_id == voto.usuario_id, Voto.prato_id == voto.prato_id)
        .first()
    )
    if existing:
        existing.rating = voto.rating
        db.commit()
        db.refresh(existing)
        return existing
    novo = Voto(**voto.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


def list_by_prato(db: Session, prato_id: str) -> List[Voto]:
    return db.query(Voto).filter(Voto.prato_id == prato_id).all()


def list_by_usuario(db: Session, usuario_id: str) -> List[Voto]:
    return db.query(Voto).filter(Voto.usuario_id == usuario_id).all()


def get_voto(db: Session, usuario_id: str, prato_id: str) -> Optional[Voto]:
    return (
        db.query(Voto)
        .filter(Voto.usuario_id == usuario_id, Voto.prato_id == prato_id)
        .first()
    )
