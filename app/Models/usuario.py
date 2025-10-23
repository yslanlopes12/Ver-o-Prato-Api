from sqlalchemy import Column, String, DateTime
import uuid
from datetime import datetime

# Corrija para o caminho correto
from app.Data.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nome = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    senha_hash = Column(String(255), nullable=False)
    criado_em = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Usuario(id={self.id}, email={self.email})>"