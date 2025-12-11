from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.Data.database import SessionLocal
from app.Repositories import usuario_repository
from app.Core.security import verify_password
from app.Schemas.usuario import UsuarioCreate, UsuarioLogin, UsuarioOut

router = APIRouter(prefix="/auth", tags=["Autenticação"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/register", response_model=UsuarioOut)
def register(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    existing = usuario_repository.get_usuario_by_email(db, usuario.email)
    if existing:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado")
    return usuario_repository.create_usuario(db, usuario)


@router.post("/login", response_model=UsuarioOut)
def login(credentials: UsuarioLogin, db: Session = Depends(get_db)):
    user = usuario_repository.get_usuario_by_email(db, credentials.email)
    if not user or not verify_password(credentials.senha, user.senha_hash):
        raise HTTPException(status_code=401, detail="Credenciais inválidas")
    return user
