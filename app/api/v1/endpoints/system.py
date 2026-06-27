from fastapi import APIRouter

from app.core.config import settings
from app.schemas.system import SystemResponse

router = APIRouter()


@router.get(
    "/version",
    response_model=SystemResponse,
)
async def version():
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.APP_ENV,
    }