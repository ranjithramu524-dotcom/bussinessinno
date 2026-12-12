from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import engine, Base
import app.models # Register all SQLAlchemy models

# Import all routers
from app.routers.auth import router as auth_router
from app.routers.businesses import router as businesses_router
from app.routers.finance import router as finance_router, transactions_router
from app.routers.inventory import router as inventory_router
from app.routers.ai import router as ai_router
from app.routers.marketplace import router as marketplace_router
from app.routers.procurement import router as procurement_router
from app.routers.investors import router as investors_router
from app.routers.schemes import router as schemes_router
from app.routers.notifications import router as notifications_router
from app.routers.community import router as community_router
from app.routers.weather import router as weather_router
from app.routers.admin import router as admin_router
from app.routers.websocket import router as ws_router

# Auto-create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="RURALAI — AI-Powered Hyperlocal Business Operating System for Rural Entrepreneurs.",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount REST API Routers
app.include_router(auth_router, prefix="/api")
app.include_router(businesses_router, prefix="/api")
app.include_router(finance_router, prefix="/api")
app.include_router(transactions_router, prefix="/api")
app.include_router(inventory_router, prefix="/api")
app.include_router(ai_router, prefix="/api")
app.include_router(marketplace_router, prefix="/api")
app.include_router(procurement_router, prefix="/api")
app.include_router(investors_router, prefix="/api")
app.include_router(schemes_router, prefix="/api")
app.include_router(notifications_router, prefix="/api")
app.include_router(community_router, prefix="/api")
app.include_router(weather_router, prefix="/api")
app.include_router(admin_router, prefix="/api")
app.include_router(ws_router)

@app.get("/api/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "service": "RURALAI Backend",
        "version": settings.VERSION,
        "database": "SQLite (data/ruralai.db)",
        "ai_mode": "Gemini" if settings.GEMINI_API_KEY else "Demo (MockAIProvider)"
    }
