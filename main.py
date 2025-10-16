from fastapi import FastAPI  # type: ignore
from app.Routes.routes import RoutesIncluder

app = FastAPI(title="Ver-o-Prato API")


RoutesIncluder.include_routes(app)  # Inclui todas as rotas de uma vez só
