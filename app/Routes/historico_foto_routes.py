from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.Data.database import get_db
from app.Schemas.historico_foto import HistoricoFotoCreate, HistoricoFotoOut
from app.Controllers import historico_foto_controller

router = APIRouter(prefix="/historico-fotos", tags=["HistoricoFotos"])


@router.post("/", response_model=HistoricoFotoOut)
def criar_historico(data: HistoricoFotoCreate, db: Session = Depends(get_db)):
  return historico_foto_controller.adicionar_foto(db, data)


@router.get("/usuario/{usuario_id}", response_model=List[HistoricoFotoOut])
def listar_historico(usuario_id: str, db: Session = Depends(get_db)):
  return historico_foto_controller.listar_fotos_usuario(db, usuario_id)
