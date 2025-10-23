from fastapi import FastAPI
from app.Routes.routes import RoutesIncluder
from app.Data.database import engine, Base  # Corrigido o caminho

# Cria as tabelas no banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Ver-o-Prato API",
    description="API para sistema de reconhecimento de pratos",
    version="1.0.0"
)

# Inclui as rotas
RoutesIncluder.include_routes(app)

@app.get("/")
def root():
    return {"message": "Bem-vindo à Ver-o-Prato API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}