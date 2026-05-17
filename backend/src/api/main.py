# main.py
# Purpose: Create FastAPI app and register routes

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.router import router

# Create the app
app = FastAPI(
    title="Codebase Intelligence API",
    description="Ask questions about any codebase using AI",
    version="1.0.0"
)

# CORS — allow frontend to call this API
# Without this, browser will block requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # in production, set specific URLs
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes — prefix means all routes start with /api
app.include_router(router, prefix="/api")


# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Codebase Intelligence API",
        "docs": "/docs",
        "health": "/api/health"
    }
