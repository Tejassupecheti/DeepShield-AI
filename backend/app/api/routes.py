from fastapi import APIRouter

from backend.app.schemas.status import Health, Info

router = APIRouter()


@router.get("/health")
def health() -> Health:
    return Health()


@router.get("/api/v1/info")
def info() -> Info:
    return Info()
