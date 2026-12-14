from fastapi import Security, HTTPException, status
from fastapi.security import APIKeyHeader
from settings import settings

api_key_header = APIKeyHeader(
    name="X-API-Key",
    description="API key required to access protected sales order endpoints.",
    auto_error=False,
)

def get_api_key(api_key: str | None = Security(api_key_header)):
    if api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API Key",
        )

    return api_key