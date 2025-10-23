from sqlalchemy.orm import Session
from app.Models.favorito import Favorito
from typing import List, Optional
import uuid

def add_favorito(db: Session, usuario_id: str, prato_id: str) -> Favorito:
    """
    Adiciona um novo favorito
    """
    favorito = Favorito(usuario_id=usuario_id, prato_id=prato_id)
    db.add(favorito)
    db.commit()
    db.refresh(favorito)
    return favorito

def list_favoritos(db: Session, usuario_id: str) -> List[Favorito]:
    """
    Lista todos os favoritos de um usuário
    """
    return db.query(Favorito).filter(Favorito.usuario_id == usuario_id).all()

def list_all_favoritos(db: Session, skip: int = 0, limit: int = 10) -> List[Favorito]:
    """
    Lista todos os favoritos com paginação
    """
    return db.query(Favorito).offset(skip).limit(limit).all()

def get_favorito(db: Session, favorito_id: str) -> Optional[Favorito]:
    """
    Busca um favorito pelo ID
    """
    return db.query(Favorito).filter(Favorito.id == favorito_id).first()

def get_favorito_by_usuario_prato(db: Session, usuario_id: str, prato_id: str) -> Optional[Favorito]:
    """
    Busca um favorito específico por usuário e prato
    """
    return db.query(Favorito).filter(
        Favorito.usuario_id == usuario_id,
        Favorito.prato_id == prato_id
    ).first()

def get_favoritos_by_prato(db: Session, prato_id: str) -> List[Favorito]:
    """
    Lista todos os favoritos de um prato específico
    """
    return db.query(Favorito).filter(Favorito.prato_id == prato_id).all()

def delete_favorito(db: Session, favorito_id: str) -> Optional[Favorito]:
    """
    Remove um favorito pelo ID
    """
    fav = db.query(Favorito).filter(Favorito.id == favorito_id).first()
    if fav:
        db.delete(fav)
        db.commit()
    return fav

def delete_favorito_by_usuario_prato(db: Session, usuario_id: str, prato_id: str) -> Optional[Favorito]:
    """
    Remove um favorito específico por usuário e prato
    """
    fav = db.query(Favorito).filter(
        Favorito.usuario_id == usuario_id,
        Favorito.prato_id == prato_id
    ).first()
    if fav:
        db.delete(fav)
        db.commit()
    return fav

def check_favorito_exists(db: Session, usuario_id: str, prato_id: str) -> bool:
    """
    Verifica se um favorito já existe para o usuário e prato
    """
    favorito = db.query(Favorito).filter(
        Favorito.usuario_id == usuario_id,
        Favorito.prato_id == prato_id
    ).first()
    return favorito is not None