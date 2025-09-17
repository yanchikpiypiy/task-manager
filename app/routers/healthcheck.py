from fastapi import APIRouter

from app.schemas.healthcheck import HealthcheckResponse

router = APIRouter()


@router.get("/", response_model=HealthcheckResponse)
def healthcheck() -> HealthcheckResponse:
    return HealthcheckResponse(status_code=200, detail="ok", result="working")
