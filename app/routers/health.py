from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str
    timestamp: str


@router.get("/health", response_model=HealthResponse, summary="Health check")
async def health_check():
    """Returns service health status. Used by Kubernetes liveness and readiness probes."""
    return HealthResponse(
        status="healthy",
        service="test-bk-git-1",
        version="1.0.0",
        timestamp=datetime.utcnow().isoformat(),
    )


@router.get("/health/ready", summary="Readiness probe")
async def readiness():
    """Kubernetes readiness probe — checks if the service is ready to accept traffic."""
    return {"status": "ready"}


@router.get("/health/live", summary="Liveness probe")
async def liveness():
    """Kubernetes liveness probe — checks if the service is alive."""
    return {"status": "alive"}
