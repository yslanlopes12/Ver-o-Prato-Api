from sqlalchemy.orm import Session

from app.Models.usuario import Usuario
from app.Core.security import get_password_hash, verify_password
from app.Schemas.usuario import UsuarioCreate, UsuarioUpdate, SenhaUpdate


def get_usuario_by_id(db: Session, usuario_id: str):
    return db.query(Usuario).filter(Usuario.id == usuario_id).first()


def get_usuario_by_email(db: Session, email: str):
    return db.query(Usuario).filter(Usuario.email == email).first()


def create_usuario(db: Session, usuario: UsuarioCreate):
    hashed = get_password_hash(usuario.senha)
    db_usuario = Usuario(
        nome=usuario.nome,
        email=usuario.email,
        senha_hash=hashed,
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario


def update_usuario(db: Session, usuario_id: str, usuario: UsuarioUpdate):
    db_usuario = get_usuario_by_id(db, usuario_id)
    if not db_usuario:
        return None
    if usuario.nome is not None:
        db_usuario.nome = usuario.nome
    if usuario.email is not None:
        db_usuario.email = usuario.email
    db.commit()
    db.refresh(db_usuario)
    return db_usuario


def update_senha(db: Session, usuario_id: str, senha_data: SenhaUpdate):
    db_usuario = get_usuario_by_id(db, usuario_id)
    if not db_usuario:
        return None
    if not verify_password(senha_data.senha_atual, db_usuario.senha_hash):
        return "invalid_password"
    db_usuario.senha_hash = get_password_hash(senha_data.nova_senha)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario


def delete_usuario(db: Session, usuario_id: str):
    db_usuario = get_usuario_by_id(db, usuario_id)
    if db_usuario:
        db.delete(db_usuario)
        db.commit()
    return db_usuario


def get_all_usuarios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Usuario).offset(skip).limit(limit).all()
