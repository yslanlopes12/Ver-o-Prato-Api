from datetime import datetime
from pydantic import BaseModel
import uuid

class PratoBase(BaseModel):
    nome: str
    origem: str
    ingredientes: str
    receita_url: str
    valor_cultural: str 
    info_nutricional: str 
    imagem_url: str 
    criado_em: datetime | None = None
    descricao: str

class PratoCreate(PratoBase):
    pass

class PratoOut(PratoBase):
    id: uuid.UUID
    criado_em: datetime

    class Config:
        from_attributes = True
