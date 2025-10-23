from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.Data.database import SessionLocal
from app.Schemas.prato import PratoCreate, PratoOut
from app.Repositories import prato_repository

router = APIRouter(prefix="/pratos", tags=["Pratos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=PratoOut)
def criar_prato(prato: PratoCreate, db: Session = Depends(get_db)):
    return prato_repository.create_prato(db, prato)

@router.get("/", response_model=List[PratoOut])
def listar_pratos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return prato_repository.list_pratos(db, skip, limit)

@router.get("/{prato_id}", response_model=PratoOut)
def buscar_prato(prato_id: str, db: Session = Depends(get_db)):
    return prato_repository.get_prato(db, prato_id)

@router.delete("/{prato_id}")
def deletar_prato(prato_id: str, db: Session = Depends(get_db)):
    return prato_repository.delete_prato(db, prato_id)
