from datetime import datetime
from pydantic import BaseModel, EmailStr, validator
import uuid

# --- BASE ---
# Schema com os campos que podem ser compartilhados
class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr

# --- CREATE ---
# Schema para receber dados ao criar um usuário (inclui a senha)
class UsuarioCreate(UsuarioBase):
    senha: str

    @validator("senha")
    def validar_senha(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("A senha deve ter pelo menos 8 caracteres")
        return v

# --- OUTPUT (A CORREÇÃO ESTÁ AQUI) ---
# Schema para retornar dados de um usuário para o frontend (NUNCA inclua a senha)
class UsuarioOut(UsuarioBase):
    id: uuid.UUID
    criado_em: datetime

    class Config:
        from_attributes = True # orm_mode = True para Pydantic v1