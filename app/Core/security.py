from passlib.context import CryptContext

# --- A ÚNICA MUDANÇA É AQUI ---
# Trocamos "bcrypt" por "argon2". A passlib cuida de todo o resto.
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifica uma senha plana contra uma senha com hash."""
    # Com Argon2, não precisamos mais truncar a senha!
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Cria o hash de uma senha."""
    # Com Argon2, não precisamos mais truncar a senha!
    return pwd_context.hash(password)