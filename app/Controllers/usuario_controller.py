from sqlalchemy.orm import Session
from app.Repositories import usuario_repository
from app.Schemas.usuario import UsuarioCreate

def criar_usuario(db: Session, usuario: UsuarioCreate):
    return usuario_repository.create_usuario(db, usuario)

def listar_usuarios(db: Session, skip: int = 0, limit: int = 10):
    return usuario_repository.list_usuarios(db, skip, limit)

def buscar_usuario(db: Session, usuario_id: str):
    return usuario_repository.get_usuario(db, usuario_id)

def excluir_usuario(db: Session, usuario_id: str):
    return usuario_repository.delete_usuario(db, usuario_id)
