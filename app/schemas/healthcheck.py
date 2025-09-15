from pydantic import BaseModel


class HealthcheckResponse(BaseModel):
    status_code: int
    detail: str
    result: str
