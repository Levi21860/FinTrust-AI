import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import engine, Base
from app.api import auth, documents, chat, admin
from app.core.config import get_settings

settings = get_settings()

# Create all DB tables on startup
Base.metadata.create_all(bind=engine)

# Ensure storage directories exist
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.CHROMADB_DIR, exist_ok=True)

app = FastAPI(
    title="FinTrust AI API",
    description="RAG-powered financial document analysis platform",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all routers
app.include_router(auth.router)
app.include_router(documents.router)
app.include_router(chat.router)
app.include_router(admin.router)


@app.get("/", tags=["health"])
def health_check():
    return {
        "status": "online",
        "app": "FinTrust AI API",
        "version": "2.0.0",
    }


@app.get("/api/health", tags=["health"])
def api_health_check():
    return health_check()
