from fastapi import APIRouter
from app.schemas.health import HealthResponse

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
)
async def health_check():
    """
    Basic health check endpoint.
    """
    return {
        "status": "healthy",
        "message": "Recruiter AI Backend is running.",
    }