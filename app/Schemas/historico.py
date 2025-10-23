from pydantic import BaseModel
import uuid

class HistoricoBase(BaseModel):
    usuario_id: uuid.UUID
    prato_id: uuid.UUID

class HistoricoOut(HistoricoBase):
    id: uuid.UUID

    class Config:
        from_attributes = True
