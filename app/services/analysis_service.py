from datetime import datetime, timezone

import google.generativeai as genai

from app.core.config import settings
from app.services.market_data import SearchItem


def _build_prompt(sector: str, items: list[SearchItem]) -> str:
    bullet_data = "\n".join(
        [
            f"- Title: {item.title}\n  Snippet: {item.snippet}\n  URL: {item.url}"
            for item in items
        ]
    )

    return f"""
You are a financial research assistant.
Analyze trade opportunities for the `{sector}` sector in India.

Use ONLY the source data below. If data is insufficient, clearly mention assumptions.
Do not provide guaranteed returns.

Return a concise markdown report with this structure:
# Trade Opportunity Report: {sector}
## 1) Market Snapshot
## 2) Current Opportunities (3-5 bullet points)
## 3) Risks and Headwinds
## 4) Suggested Watchlist Metrics
## 5) Short-Term Outlook (2-6 weeks)
## 6) Compliance Note

Source data:
{bullet_data}
""".strip()


def _fallback_markdown(sector: str, items: list[SearchItem]) -> str:
    source_lines = "\n".join([f"- [{item.title}]({item.url})" for item in items[:5]])
    return f"""# Trade Opportunity Report: {sector}
## 1) Market Snapshot
Recent public web signals indicate active movement in the {sector} sector in India. Momentum should be validated with live price and volume data before execution.

## 2) Current Opportunities
- Track companies with improving quarterly commentary and volume expansion.
- Watch event-driven catalysts (policy changes, earnings, export/import shifts).
- Prefer setups with clear entry/exit rules and strict risk caps.

## 3) Risks and Headwinds
- Macro volatility can quickly invalidate short-term setups.
- News quality may vary; verify sources before acting.
- Sector-wide sentiment shifts can affect even fundamentally strong names.

## 4) Suggested Watchlist Metrics
- Relative strength vs benchmark index
- Delivery volume trends
- Earnings revisions and management guidance
- Regulatory and policy updates

## 5) Short-Term Outlook (2-6 weeks)
Bias is cautiously opportunistic, provided confirmation from price action and liquidity. Avoid concentrated exposure.

## 6) Compliance Note
This report is educational and not investment advice.

### Sources
{source_lines if source_lines else "- No reliable sources collected."}
"""


async def generate_markdown_report(sector: str, items: list[SearchItem]) -> str:
    if not settings.gemini_api_key:
        return _fallback_markdown(sector, items)

    try:
        genai.configure(api_key=settings.gemini_api_key)
        model = genai.GenerativeModel(settings.gemini_model)
        prompt = _build_prompt(sector, items)
        response = model.generate_content(prompt)
        text = (response.text or "").strip()
        if not text:
            return _fallback_markdown(sector, items)
        return text
    except Exception:
        # Graceful fallback ensures endpoint still works if Gemini fails.
        return _fallback_markdown(sector, items)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)
