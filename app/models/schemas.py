from datetime import datetime

from pydantic import BaseModel, Field


class AnalyzeResponse(BaseModel):
    sector: str = Field(..., description="Sector provided by the user.")
    generated_at: datetime = Field(..., description="UTC generation time.")
    sources: list[str] = Field(default_factory=list, description="Collected source URLs.")
    report_markdown: str = Field(..., description="Structured markdown report.")
