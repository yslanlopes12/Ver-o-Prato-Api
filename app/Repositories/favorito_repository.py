from sqlalchemy.orm import Session
from app.Models.favorito import Favorito

def add_favorito(db: Session, usuario_id: str, prato_id: str):
    favorito = Favorito(usuario_id=usuario_id, prato_id=prato_id)
    db.add(favorito)
    db.commit()
    db.refresh(favorito)
    return favorito

def list_favoritos(db: Session, usuario_id: str):
    return db.query(Favorito).filter(Favorito.usuario_id == usuario_id).all()

def delete_favorito(db: Session, favorito_id: str):
    fav = db.query(Favorito).filter(Favorito.id == favorito_id).first()
    if fav:
        db.delete(fav)
        db.commit()
    return fav
