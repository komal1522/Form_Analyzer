"""
FastAPI Backend - Smart Form Analyzer
Main entry point for the API server
Production-ready configuration
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
from api.routes import router
from api.auth_routes import auth_router
from middleware import setup_middleware
from exceptions import setup_exception_handlers
from logger_config import logger, setup_logging

# Load environment variables
load_dotenv()

# Setup logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logger = setup_logging(log_level)

# Initialize FastAPI app
app = FastAPI(
    title="Smart Form Analyzer API",
    description="AI-powered form analyzer with NLP and RAG capabilities",
    version="1.0.0",
    docs_url="/docs" if os.getenv("ENVIRONMENT") != "production" else None,
    redoc_url="/redoc" if os.getenv("ENVIRONMENT") != "production" else None
)

# CORS middleware - configure for production
allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup production middleware
app = setup_middleware(app)

# Setup exception handlers
app = setup_exception_handlers(app)

# Include API routes
app.include_router(auth_router, prefix="/api/auth", tags=["authentication"])
app.include_router(router, prefix="/api", tags=["api"])

# Startup event
@app.on_event("startup")
async def startup_event():
    """Log application startup"""
    logger.info("application_started", environment=os.getenv("ENVIRONMENT", "development"))

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Log application shutdown"""
    logger.info("application_shutdown")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Smart Form Analyzer API is running!",
        "status": "healthy"
    }

@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "service": "Smart Form Analyzer API"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

