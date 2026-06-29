from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncEngine

from app.api.routers import auth, documents, validations
from app.core.config import settings
from app.database.models import Base
from app.database.session import engine

app = FastAPI(
    title='AI Term Sheet Validation',
    version='0.1.0',
    description='Enterprise-grade backend for term sheet validation using OCR and AI.',
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.frontend_origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

@app.on_event('startup')
async def create_database() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth, prefix='/api/auth', tags=['Authentication'])
app.include_router(documents, prefix='/api/documents', tags=['Documents'])
app.include_router(validations, prefix='/api/validations', tags=['Validations'])

@app.get('/api/health', summary='Health check')
async def health_check() -> dict:
    return {'status': 'ok', 'service': 'term-sheet-validation'}
