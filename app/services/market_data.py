from dataclasses import dataclass

from duckduckgo_search import DDGS

from app.core.config import settings


@dataclass
class SearchItem:
    title: str
    snippet: str
    url: str


async def fetch_sector_news(sector: str) -> list[SearchItem]:
    """
    Collect recent market context using DuckDuckGo search.
    In production, this can be replaced with paid news/market APIs.
    """
    query = f"{sector} sector India market trends stock news latest"
    items: list[SearchItem] = []

    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=settings.max_news_items)
        for result in results:
            title = result.get("title", "").strip()
            snippet = result.get("body", "").strip()
            url = result.get("href", "").strip()
            if not title or not url:
                continue
            items.append(SearchItem(title=title, snippet=snippet, url=url))

    return items
