from sqlalchemy.orm import Session
from app.Repositories import favorito_repository
from app.Schemas.favorito import FavoritoBase
from typing import List

def criar_favorito(db: Session, usuario_id: str, prato_id: str):
    return favorito_repository.add_favorito(db, usuario_id, prato_id)

def listar_favoritos_usuario(db: Session, usuario_id: str) -> List:
    return favorito_repository.list_favoritos(db, usuario_id)

def listar_todos_favoritos(db: Session, skip: int = 0, limit: int = 10) -> List:
    return favorito_repository.list_all_favoritos(db, skip, limit)

def buscar_favorito(db: Session, favorito_id: str):
    return favorito_repository.get_favorito(db, favorito_id)

def buscar_favorito_por_usuario_prato(db: Session, usuario_id: str, prato_id: str):
    return favorito_repository.get_favorito_by_usuario_prato(db, usuario_id, prato_id)

def buscar_favoritos_por_prato(db: Session, prato_id: str) -> List:
    return favorito_repository.get_favoritos_by_prato(db, prato_id)

def verificar_favorito_existe(db: Session, usuario_id: str, prato_id: str) -> bool:
    return favorito_repository.check_favorito_exists(db, usuario_id, prato_id)

def excluir_favorito(db: Session, favorito_id: str):
    return favorito_repository.delete_favorito(db, favorito_id)

def excluir_favorito_por_usuario_prato(db: Session, usuario_id: str, prato_id: str):
    return favorito_repository.delete_favorito_by_usuario_prato(db, usuario_id, prato_id)