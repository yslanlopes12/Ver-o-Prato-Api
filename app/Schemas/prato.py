from datetime import datetime
from pydantic import BaseModel
import uuid

class PratoBase(BaseModel):
    nome: str
    nome_en: str | None = None
    origem: str
    origem_en: str | None = None
    ingredientes: str
    ingredientes_en: str | None = None
    receita_url: str
    valor_cultural: str | None = None
    info_nutricional: str | None = None
    imagem_url: str
    criado_em: datetime | None = None
    descricao: str
    descricao_en: str | None = None

class PratoCreate(PratoBase):
    pass

class PratoOut(PratoBase):
    id: uuid.UUID
    criado_em: datetime

    class Config:
        from_attributes = True
