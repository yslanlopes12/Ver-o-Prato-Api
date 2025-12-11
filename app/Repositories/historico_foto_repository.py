from sqlalchemy.orm import Session
from typing import List
from app.Models.historico_foto import HistoricoFoto
from app.Schemas.historico_foto import HistoricoFotoCreate


def add_foto(db: Session, data: HistoricoFotoCreate) -> HistoricoFoto:
    foto = HistoricoFoto(**data.model_dump())
    db.add(foto)
    db.commit()
    db.refresh(foto)
    return foto


def list_by_usuario(db: Session, usuario_id: str) -> List[HistoricoFoto]:
    return db.query(HistoricoFoto).filter(HistoricoFoto.usuario_id == usuario_id).order_by(HistoricoFoto.criado_em.desc()).all()
