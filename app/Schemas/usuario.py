from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, validator
import uuid


class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr


class UsuarioCreate(UsuarioBase):
    senha: str

    @validator("senha")
    def validar_senha(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("A senha deve ter pelo menos 8 caracteres")
        return v


class UsuarioLogin(BaseModel):
    email: EmailStr
    senha: str


class UsuarioUpdate(BaseModel):
    nome: Optional[str] = None
    email: Optional[EmailStr] = None


class SenhaUpdate(BaseModel):
    senha_atual: str
    nova_senha: str

    @validator("nova_senha")
    def validar_nova_senha(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("A senha deve ter pelo menos 8 caracteres")
        return v


class UsuarioOut(UsuarioBase):
    id: uuid.UUID
    criado_em: datetime

    class Config:
        from_attributes = True
