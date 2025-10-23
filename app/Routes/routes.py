from fastapi import FastAPI
from app.Routes import usuario_routes, prato_routes, fav_routes, vision_router

class RoutesIncluder:
    @staticmethod
    def include_routes(app: FastAPI):
        app.include_router(usuario_routes.router)
        app.include_router(prato_routes.router)
        app.include_router(fav_routes.router)
        app.include_router(vision_router.router)

