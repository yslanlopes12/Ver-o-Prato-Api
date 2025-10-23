from sqlalchemy import Column, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from Data.database import Base

class Historico(Base):
    __tablename__ = "historico"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    usuario_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id", ondelete="CASCADE"))
    prato_id = Column(UUID(as_uuid=True), ForeignKey("pratos.id", ondelete="CASCADE"))
    consultado_em = Column(DateTime(timezone=True), server_default=func.now())
