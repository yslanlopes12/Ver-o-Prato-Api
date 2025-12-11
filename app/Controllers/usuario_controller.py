from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.Repositories import usuario_repository
from app.Schemas.usuario import UsuarioCreate, UsuarioUpdate, SenhaUpdate


def criar_usuario(db: Session, usuario: UsuarioCreate):
    existing = usuario_repository.get_usuario_by_email(db, usuario.email)
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email já cadastrado")
    return usuario_repository.create_usuario(db, usuario)


def listar_usuarios(db: Session, skip: int = 0, limit: int = 10):
    return usuario_repository.get_all_usuarios(db, skip, limit)


def buscar_usuario(db: Session, usuario_id: str):
    usuario = usuario_repository.get_usuario_by_id(db, usuario_id)
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado")
    return usuario


def atualizar_usuario(db: Session, usuario_id: str, usuario_update: UsuarioUpdate):
    usuario = usuario_repository.update_usuario(db, usuario_id, usuario_update)
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado")
    return usuario


def alterar_senha(db: Session, usuario_id: str, senha_data: SenhaUpdate):
    result = usuario_repository.update_senha(db, usuario_id, senha_data)
    if result is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado")
    if result == "invalid_password":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Senha atual inválida")
    return result


def excluir_usuario(db: Session, usuario_id: str):
    usuario = usuario_repository.delete_usuario(db, usuario_id)
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuário não encontrado")
    return usuario
