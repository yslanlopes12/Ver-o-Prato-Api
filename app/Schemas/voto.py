from pydantic import BaseModel
import uuid


class VotoBase(BaseModel):
    usuario_id: uuid.UUID
    prato_id: uuid.UUID
    rating: int


class VotoOut(VotoBase):
    id: uuid.UUID

    class Config:
        from_attributes = True
