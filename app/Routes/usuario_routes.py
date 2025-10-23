from fastapi import APIRouter, Depends, HTTPException, status
import logging
from sqlalchemy.orm import Session
from typing import List
from app.Data.database import get_db  # Importe do arquivo central
from app.Schemas.usuario import UsuarioCreate, UsuarioOut
from app.Controllers import usuario_controller

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

# REMOVA esta função get_db() duplicada - já existe em app.Data.database
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

logging.basicConfig(level=logging.DEBUG)

@router.post("/", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
async def criar_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    try:
        return usuario_controller.criar_usuario(db, usuario)
    except ValueError as e:
        if "Email já cadastrado" in str(e):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email já está em uso"
            )
        logging.error(f"Erro de validação: {e}")
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))
    except Exception as e:
        logging.error(f"Erro interno: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )

@router.get("/", response_model=List[UsuarioOut])
def listar_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    try:
        return usuario_controller.listar_usuarios(db, skip=skip, limit=limit)
    except Exception as e:
        logging.error(f"Erro ao listar usuários: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao listar usuários"
        )

@router.get("/{usuario_id}", response_model=UsuarioOut)
def buscar_usuario(usuario_id: str, db: Session = Depends(get_db)):
    try:
        return usuario_controller.buscar_usuario(db, usuario_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

@router.delete("/{usuario_id}", response_model=UsuarioOut)
def excluir_usuario(usuario_id: str, db: Session = Depends(get_db)):
    try:
        return usuario_controller.excluir_usuario(db, usuario_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )