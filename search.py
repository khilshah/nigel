"""Web search using DuckDuckGo."""

from ddgs import DDGS

WEB_SEARCH_SCHEMA = {
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Search the web for current information.",
        "parameters": {
            "type": "object",
            "required": ["query"],
            "properties": {
                "query": {"type": "string", "description": "Search query"},
            },
        },
    },
}


def web_search(query: str, max_results: int = 5) -> str:
    """Search the web and return formatted results."""
    results = DDGS().text(query, max_results=max_results) or []
    if not results:
        return "No results found."

    return "\n".join(
        f"{i}. {r.get('title', '')}\n   {r.get('href', '')}\n   {r.get('body', '')}"
        for i, r in enumerate(results, 1)
    )
