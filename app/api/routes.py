import re

from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.core.rate_limiter import rate_limiter
from app.core.security import validate_api_key
from app.models.schemas import AnalyzeResponse
from app.services.analysis_service import generate_markdown_report, utc_now
from app.services.market_data import fetch_sector_news

router = APIRouter(tags=["analysis"])

SECTOR_PATTERN = re.compile(r"^[A-Za-z][A-Za-z\s\-]{1,48}[A-Za-z]$")


def validate_sector(sector: str) -> str:
    normalized = sector.strip().lower()
    if not SECTOR_PATTERN.match(normalized):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=(
                "Invalid sector format. Use only letters, spaces, hyphens; "
                "length 3-50 characters."
            ),
        )
    return normalized


@router.get("/analyze/{sector}", response_model=AnalyzeResponse)
async def analyze_sector(
    sector: str,
    request: Request,
    principal: str = Depends(validate_api_key),
) -> AnalyzeResponse:
    validated_sector = validate_sector(sector)
    session_id = getattr(request.state, "session_id", "unknown-session")
    rate_key = f"{principal}:{session_id}"
    rate_limiter.enforce(rate_key)

    data_items = await fetch_sector_news(validated_sector)
    report_md = await generate_markdown_report(validated_sector, data_items)
    source_urls = list(dict.fromkeys(item.url for item in data_items))

    return AnalyzeResponse(
        sector=validated_sector,
        generated_at=utc_now(),
        sources=source_urls,
        report_markdown=report_md,
    )
