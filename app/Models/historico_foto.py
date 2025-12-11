from sqlalchemy import Column, ForeignKey, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from app.Data.database import Base


class HistoricoFoto(Base):
    __tablename__ = "historico_fotos"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    usuario_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id", ondelete="CASCADE"))
    prato_id = Column(UUID(as_uuid=True), ForeignKey("pratos.id", ondelete="SET NULL"), nullable=True)
    foto_url = Column(Text, nullable=False)
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
