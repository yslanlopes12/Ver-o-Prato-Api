from sqlalchemy.orm import Session
from app.Models.prato import Prato
from app.Schemas.prato import PratoBase

def create_prato(db: Session, prato: PratoBase):
    db_prato = Prato(**prato.model_dump())
    db.add(db_prato)
    db.commit()
    db.refresh(db_prato)
    return db_prato

def get_prato(db: Session, prato_id: str):
    return db.query(Prato).filter(Prato.id == prato_id).first()

def get_prato_by_nome(db: Session, nome: str):
    return db.query(Prato).filter(Prato.nome.ilike(f"%{nome}%")).all()

def list_pratos(db: Session, skip: int = 0, limit: int = 10):
    return db.query(Prato).offset(skip).limit(limit).all()

def delete_prato(db: Session, prato_id: str):
    prato = get_prato(db, prato_id)
    if prato:
        db.delete(prato)
        db.commit()
    return prato
