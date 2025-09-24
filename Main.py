from fastapi import FastAPI
from app.Routes.routes import RoutesIncluder

app = FastAPI(title="Ver-o-Prato API")


RoutesIncluder.include_routes(app) # Inclui todas as rotas de uma vez só

# @app.get("/health")
# def health():
#     return {"status": "ok"}
