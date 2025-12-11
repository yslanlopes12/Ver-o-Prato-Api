from pydantic import BaseModel
import uuid


class HistoricoFotoCreate(BaseModel):
    usuario_id: uuid.UUID
    prato_id: uuid.UUID | None = None
    foto_url: str


class HistoricoFotoOut(HistoricoFotoCreate):
    id: uuid.UUID

    class Config:
        from_attributes = True
