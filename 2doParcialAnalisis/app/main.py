from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.products import router as products_router
from app.models.product import Base
from app.db.session import engine

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version="1.0.0",
        openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
        docs_url="/docs",
        redoc_url="/redoc",
    )
    app.include_router(products_router, prefix=settings.API_V1_PREFIX)

    # Desarrollo con SQLite: crea tablas si hiciera falta (Alembic ya las creó)
    Base.metadata.create_all(bind=engine)
    return app

app = create_app()
