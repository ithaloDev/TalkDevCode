from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api import api_router
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import Base, engine
from app.core.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Executa ações na inicialização e encerramento do app."""
    # Cria todas as tabelas no banco de dados SQLite caso elas não existam
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

def create_app() -> FastAPI:
    """inicializar e configurar o APP."""
    
    if settings.ENVIRONMENT.lower() == "production" and settings.JWT_SECRET_KEY == "CHANGE-ME-IN-ENVIRONMENT":
        raise RuntimeError("Configure JWT_SECRET_KEY antes de iniciar em produção.")
    
    app = FastAPI(
        title="Talk Dev Code API",
        description="Sistema de blog",
        version="1.0.0",
        lifespan=lifespan
    )
    
    app.include_router(api_router, prefix="/api")

    app.add_middleware(
      CORSMiddleware,
      allow_origins=settings.cors_origins,
      allow_credentials=True,
      allow_methods=["*"],
      allow_headers=["Authorization", "Content-Type"]
    )
    
    return app
