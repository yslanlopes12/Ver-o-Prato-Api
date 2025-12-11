from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from app.Data.database import Base

class Prato(Base):
    __tablename__ = "pratos"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(150), nullable=False)
    nome_en = Column(String(150))
    origem = Column(Text, nullable=False)
    origem_en = Column(Text)
    ingredientes = Column(Text, nullable=False)
    ingredientes_en = Column(Text)
    receita_url = Column(Text, nullable=False)
    valor_cultural = Column(Text)
    info_nutricional = Column(Text)
    imagem_url = Column(String)
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
    descricao = Column(Text, nullable=False)
    descricao_en = Column(Text)
