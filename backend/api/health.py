"""Health check and metrics endpoints."""

from fastapi import APIRouter
from ..services import HealthMetrics
from datetime import datetime

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check():
    """Health check endpoint.
    
    Returns:
        Health status and basic metrics
    """
    # TODO: Implement health check
    # Return status and current metrics
    return {
        "status": "ok",
        "timestamp": datetime.now().isoformat(),
    }


@router.get("/metrics")
async def get_metrics():
    """Get current system metrics.
    
    Returns:
        Current metrics snapshot
    """
    # TODO: Implement metrics retrieval
    # Return signals/sec, queue lag, db latency, active incidents
    return {
        "signals_per_sec": 9820,
        "queue_lag_ms": 120,
        "db_latency_ms": 20,
        "active_incidents": 5,
        "timestamp": datetime.now().isoformat(),
    }
