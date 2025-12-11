from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.Data.database import get_db
from app.Schemas.voto import VotoBase, VotoOut
from app.Controllers import voto_controller

router = APIRouter(prefix="/votos", tags=["Votos"])


@router.post("/", response_model=VotoOut)
def votar(voto: VotoBase, db: Session = Depends(get_db)):
    if voto.rating < 1 or voto.rating > 5:
        raise HTTPException(status_code=400, detail="Rating deve ser entre 1 e 5")
    return voto_controller.registrar_voto(db, voto)


@router.get("/prato/{prato_id}", response_model=List[VotoOut])
def votos_prato(prato_id: str, db: Session = Depends(get_db)):
    return voto_controller.listar_votos_prato(db, prato_id)


@router.get("/usuario/{usuario_id}", response_model=List[VotoOut])
def votos_usuario(usuario_id: str, db: Session = Depends(get_db)):
    return voto_controller.listar_votos_usuario(db, usuario_id)


@router.get("/{usuario_id}/{prato_id}", response_model=VotoOut)
def voto_usuario_prato(usuario_id: str, prato_id: str, db: Session = Depends(get_db)):
    voto = voto_controller.buscar_voto(db, usuario_id, prato_id)
    if not voto:
        raise HTTPException(status_code=404, detail="Voto não encontrado")
    return voto
