from fastapi import APIRouter, Depends, HTTPException
import logging
from sqlalchemy.orm import Session
from typing import List
from app.Data.database import SessionLocal
from app.Schemas.usuario import UsuarioCreate, UsuarioOut
from app.Controllers import usuario_controller

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

logging.basicConfig(level=logging.DEBUG)

@router.post("/", response_model=UsuarioOut)
async def criar_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    try:
        return usuario_controller.criar_usuario(db, usuario)
    except ValueError as e:
        logging.error(f"Erro de validação: {e}")
        raise HTTPException(status_code=422, detail=str(e))

@router.get("/", response_model=List[UsuarioOut])
def listar_usuarios(db: Session = Depends(get_db)):
    return usuario_controller.listar_usuarios(db)

@router.get("/{usuario_id}", response_model=UsuarioOut)
def buscar_usuario(usuario_id: str, db: Session = Depends(get_db)):
    return usuario_controller.buscar_usuario(db, usuario_id)

@router.delete("/{usuario_id}", response_model=UsuarioOut)
def excluir_usuario(usuario_id: str, db: Session = Depends(get_db)):
    return usuario_controller.excluir_usuario(db, usuario_id)
