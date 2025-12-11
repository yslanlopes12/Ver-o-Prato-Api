from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from app.Data.database import SessionLocal
from app.Schemas.favorito import FavoritoOut
from app.Controllers import fav_controller

router = APIRouter(prefix="/favoritos", tags=["Favoritos"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class FavoritoBody(BaseModel):
    usuario_id: str
    prato_id: str


@router.post("/", response_model=FavoritoOut)
def criar_favorito(body: FavoritoBody, db: Session = Depends(get_db)):
    if fav_controller.verificar_favorito_existe(db, body.usuario_id, body.prato_id):
        raise HTTPException(status_code=400, detail="Favorito já existe")
    return fav_controller.criar_favorito(db, body.usuario_id, body.prato_id)


@router.get("/", response_model=List[FavoritoOut])
def listar_todos_favoritos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return fav_controller.listar_todos_favoritos(db, skip, limit)


@router.get("/usuario/{usuario_id}", response_model=List[FavoritoOut])
def listar_favoritos_usuario(usuario_id: str, db: Session = Depends(get_db)):
    return fav_controller.listar_favoritos_usuario(db, usuario_id)


@router.get("/prato/{prato_id}", response_model=List[FavoritoOut])
def listar_favoritos_prato(prato_id: str, db: Session = Depends(get_db)):
    return fav_controller.buscar_favoritos_por_prato(db, prato_id)


@router.get("/{favorito_id}", response_model=FavoritoOut)
def buscar_favorito(favorito_id: str, db: Session = Depends(get_db)):
    favorito = fav_controller.buscar_favorito(db, favorito_id)
    if not favorito:
        raise HTTPException(status_code=404, detail="Favorito não encontrado")
    return favorito


@router.delete("/usuario/{usuario_id}/prato/{prato_id}")
def deletar_favorito_por_usuario_prato(usuario_id: str, prato_id: str, db: Session = Depends(get_db)):
    favorito = fav_controller.excluir_favorito_por_usuario_prato(db, usuario_id, prato_id)
    if not favorito:
        raise HTTPException(status_code=404, detail="Favorito não encontrado")
    return {"message": "Favorito deletado com sucesso"}
