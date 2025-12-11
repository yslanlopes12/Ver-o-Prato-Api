from passlib.context import CryptContext
from passlib.exc import UnknownHashError

# Usa argon2 (sem limite de 72 caracteres e mais seguro).
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        return pwd_context.verify(plain_password, hashed_password)
    except UnknownHashError:
        return False


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)
