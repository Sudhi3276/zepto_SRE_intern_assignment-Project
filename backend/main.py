"""FastAPI main application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import signals, work_items, rca, health

# Create FastAPI app
app = FastAPI(
    title="Incident Management System",
    description="IMS - Scalable incident detection and management",
    version="0.1.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router)
app.include_router(signals.router)
app.include_router(work_items.router)
app.include_router(rca.router)


@app.on_event("startup")
async def startup_event():
    """Initialize on startup."""
    print("Starting Incident Management System...")
    # TODO: Initialize services
    # - Connect to databases
    # - Start Kafka consumer
    # - Initialize Redis
    pass


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    print("Shutting down Incident Management System...")
    # TODO: Cleanup
    pass


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
