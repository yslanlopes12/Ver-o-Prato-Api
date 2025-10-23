from sqlalchemy.orm import Session
from app.Repositories import prato_repository
from app.Schemas.prato import PratoBase

def criar_prato(db: Session, prato: PratoBase):
    return prato_repository.create_prato(db, prato)

def listar_pratos(db: Session, skip: int = 0, limit: int = 10):
    return prato_repository.list_pratos(db, skip, limit)

def buscar_prato(db: Session, prato_id: str):
    return prato_repository.get_prato(db, prato_id)

def buscar_prato_nome(db: Session, nome):
    return prato_repository.get_prato_by_nome(db, nome)

def excluir_prato(db: Session, prato_id: str):
    return prato_repository.delete_prato(db, prato_id)
