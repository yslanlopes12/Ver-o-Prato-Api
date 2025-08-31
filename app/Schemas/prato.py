from pydantic import BaseModel
import uuid

class PratoBase(BaseModel):
    nome: str
    origem: str
    ingredientes: str
    modo_preparo: str
    valor_cultural: str | None = None
    info_nutricional: str | None = None
    imagem_url: str | None = None

class PratoCreate(PratoBase):
    pass

class PratoOut(PratoBase):
    id: uuid.UUID

    class Config:
        from_attributes = True
