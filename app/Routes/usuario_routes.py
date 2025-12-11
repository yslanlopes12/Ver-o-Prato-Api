from fastapi import APIRouter, Depends, HTTPException
import logging
from sqlalchemy.orm import Session
from typing import List
from app.Data.database import get_db
from app.Schemas.usuario import UsuarioCreate, UsuarioOut, UsuarioUpdate, SenhaUpdate
from app.Controllers import usuario_controller

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

logging.basicConfig(level=logging.DEBUG)


@router.post("/", response_model=UsuarioOut, status_code=201)
async def criar_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    try:
        return usuario_controller.criar_usuario(db, usuario)
    except HTTPException as e:
        raise e
    except Exception as e:
        logging.error(f"Erro interno: {e}")
        raise HTTPException(status_code=500, detail="Erro interno do servidor")


@router.get("/", response_model=List[UsuarioOut])
def listar_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return usuario_controller.listar_usuarios(db, skip=skip, limit=limit)


@router.get("/{usuario_id}", response_model=UsuarioOut)
def buscar_usuario(usuario_id: str, db: Session = Depends(get_db)):
    return usuario_controller.buscar_usuario(db, usuario_id)


@router.put("/{usuario_id}", response_model=UsuarioOut)
def atualizar_usuario(usuario_id: str, usuario: UsuarioUpdate, db: Session = Depends(get_db)):
    return usuario_controller.atualizar_usuario(db, usuario_id, usuario)


@router.put("/{usuario_id}/senha", response_model=UsuarioOut)
def alterar_senha(usuario_id: str, senha_data: SenhaUpdate, db: Session = Depends(get_db)):
    return usuario_controller.alterar_senha(db, usuario_id, senha_data)


@router.delete("/{usuario_id}", response_model=UsuarioOut)
def excluir_usuario(usuario_id: str, db: Session = Depends(get_db)):
    return usuario_controller.excluir_usuario(db, usuario_id)
