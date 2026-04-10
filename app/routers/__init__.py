from fastapi import APIRouter
from app.routers import health  # noqa: F401 — imported for app inclusion

router = APIRouter()

# Register additional routers here:
# from app.routers import items
# router.include_router(items.router, prefix="/items", tags=["Items"])
