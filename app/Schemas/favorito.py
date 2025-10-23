from pydantic import BaseModel
import uuid

class FavoritoBase(BaseModel):
    usuario_id: uuid.UUID
    prato_id: uuid.UUID

class FavoritoOut(FavoritoBase):
    id: uuid.UUID

    class Config:
        from_attributes = True
