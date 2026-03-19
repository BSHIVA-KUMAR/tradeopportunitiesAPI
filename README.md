# Trade Opportunities API (FastAPI)

FastAPI service that accepts a sector name and returns a structured markdown report with current trade opportunities for India.

## Features
- `GET /analyze/{sector}` main endpoint
- Input validation for sector names
- API key authentication (or guest mode)
- In-memory rate limiting per auth principal + session
- Session tracking with HTTP-only cookie
- Web data collection using DuckDuckGo search
- AI analysis using Gemini (with graceful fallback if unavailable)
- OpenAPI docs at `/docs`

## Project Structure
```text
app/
  api/routes.py              # Endpoint and request flow
  core/config.py             # Environment settings
  core/security.py           # Authentication dependency
  core/rate_limiter.py       # In-memory rate limiting
  middleware/session.py      # Session cookie middleware
  models/schemas.py          # Response model
  services/market_data.py    # Web data collection
  services/analysis_service.py # Gemini + markdown generation
  main.py                    # FastAPI app bootstrap
```

## Setup
1. Create virtual environment:
   - Windows PowerShell:
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Configure environment:
   ```powershell
   Copy-Item .env.example .env
   ```
4. Update `.env` values:
   - `API_KEY` with your custom key
   - `GEMINI_API_KEY` (optional but recommended)

## Run
```powershell
uvicorn app.main:app --reload
```

## API Usage
### Health
```http
GET /
```

### Analyze Sector
```http
GET /analyze/pharmaceuticals
X-API-Key: changeme
```

### Response Shape
```json
{
  "sector": "pharmaceuticals",
  "generated_at": "2026-03-19T11:22:33.123456+00:00",
  "sources": ["https://..."],
  "report_markdown": "# Trade Opportunity Report: pharmaceuticals\n..."
}
```

## Security and Validation
- Invalid sector names return `422`
- Missing/invalid API key returns `401` (unless guest auth is enabled)
- Rate limit exceeded returns `429`
- Gemini/API errors degrade gracefully to a fallback markdown report

## Submission Notes
- In-memory state resets when server restarts (as per assignment)
- Add request logs and unit tests if extra time is available
- Keep README and API docs aligned with behavior
