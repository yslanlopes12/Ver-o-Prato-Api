import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.Models.usuario import Usuario
from app.Schemas.usuario import UsuarioCreate
from app.Core.security import get_password_hash

def criar_usuario(db: Session, usuario: UsuarioCreate):
    existing = db.query(Usuario).filter(Usuario.email == usuario.email).first()
    if existing:
        # Usa HTTPException para retornar um erro 400 (Bad Request)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já cadastrado"
        )

    db_usuario = Usuario(
        id=str(uuid.uuid4()),
        nome=usuario.nome,
        email=usuario.email,
        senha_hash=get_password_hash(usuario.senha),
        criado_em=datetime.utcnow()
    )
    
    try:
        db.add(db_usuario)
        db.commit()
        db.refresh(db_usuario)
        return db_usuario
    except Exception as e:
        db.rollback()
        # Se ocorrer um erro de banco, retorna um erro 500 (Internal Server Error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro de banco de dados ao criar usuário: {str(e)}"
        )

def buscar_usuario(db: Session, usuario_id: str):
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        # Usa HTTPException para retornar um erro 404 (Not Found)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )
    return usuario

def get_usuario_by_email(db: Session, email: str):
    return db.query(Usuario).filter(Usuario.email == email).first()

def excluir_usuario(db: Session, usuario_id: str):
    # A função buscar_usuario já levanta o erro 404 se não encontrar
    db_usuario = buscar_usuario(db, usuario_id)
    
    db.delete(db_usuario)
    db.commit()
    # Não é necessário retornar o objeto aqui, pois ele foi deletado
    return {"message": "Usuário deletado com sucesso"}

def listar_usuarios(db: Session, skip: int = 0, limit: int = 10):
    return db.query(Usuario).offset(skip).limit(limit).all()