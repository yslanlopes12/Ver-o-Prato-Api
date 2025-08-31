from datetime import datetime 
from pydantic import BaseModel, ConfigDict, EmailStr
import uuid

class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr

class UsuarioCreate(UsuarioBase):
    nome: str
    email: EmailStr
    senha: str

class UsuarioOut(UsuarioBase):
    id: uuid.UUID
    nome: str
    email: EmailStr
    criado_em: datetime
    #atualizado_em: Optional[datetime] = None
    
    class Config:
        from_attributes = True
