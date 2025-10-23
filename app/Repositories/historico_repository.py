from sqlalchemy.orm import Session
from app.Models.historico import Historico

def add_historico(db: Session, usuario_id: str, prato_id: str):
    historico = Historico(usuario_id=usuario_id, prato_id=prato_id)
    db.add(historico)
    db.commit()
    db.refresh(historico)
    return historico

def list_historico(db: Session, usuario_id: str):
    return db.query(Historico).filter(Historico.usuario_id == usuario_id).all()
