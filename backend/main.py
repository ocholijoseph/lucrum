"""
Lucrum - AI-Powered Financial Statement Generator
Main FastAPI application entry point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
import uvicorn

# Import API routers
from src.api.endpoints.trial_balance import router as trial_balance_router

app = FastAPI(
    title="Lucrum Financial Statement Generator",
    description="AI-powered IFRS-compliant financial statement generation from trial balances",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Security middleware
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1", "*.lucrum.ai"]
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # Frontend dev servers
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(trial_balance_router)

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Lucrum Financial Statement Generator API",
        "status": "healthy",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """Detailed health check for monitoring"""
    return {
        "status": "healthy",
        "database": "pending",  # Will be updated when DB is connected
        "redis": "pending",     # Will be updated when Redis is connected
        "services": {
            "validation": "ready",
            "classification": "ready", 
            "statement_generation": "ready",
            "export": "ready"
        }
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
