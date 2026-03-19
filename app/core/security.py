from fastapi import Header, HTTPException, status

from app.core.config import settings


async def validate_api_key(x_api_key: str | None = Header(default=None, alias="X-API-Key")) -> str:
    """
    Simple API-key authentication.
    Returns a stable auth principal string used by rate limiting.
    """
    if settings.allow_guest_auth:
        return "guest"

    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Missing API key in `{settings.api_key_header_name}` header.",
        )

    if x_api_key != settings.api_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key.")

    return f"api_key:{x_api_key[:6]}"
