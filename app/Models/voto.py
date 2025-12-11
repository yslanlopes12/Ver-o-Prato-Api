from sqlalchemy import Column, Integer, ForeignKey, DateTime, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from app.Data.database import Base


class Voto(Base):
    __tablename__ = "votos"
    __table_args__ = (UniqueConstraint("usuario_id", "prato_id", name="votos_usuario_prato_uniq"),)

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    usuario_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id", ondelete="CASCADE"))
    prato_id = Column(UUID(as_uuid=True), ForeignKey("pratos.id", ondelete="CASCADE"))
    rating = Column(Integer, nullable=False)
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
