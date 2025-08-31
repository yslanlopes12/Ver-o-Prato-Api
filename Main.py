from fastapi import FastAPI
from app.Routes import usuario_routes, prato_routes

app = FastAPI(title="Ver-o-Prato API")

app.include_router(usuario_routes.router)
app.include_router(prato_routes.router)
# app.include_router(historico_routes.router)
# app.include_router(favorito_routes.router)
# app.include_router(auth_routes.router)

@app.get("/health")
def health():
    return {"status": "ok"}
