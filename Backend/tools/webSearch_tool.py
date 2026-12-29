from ddgs import DDGS
from langchain_core.tools import tool


@tool
def web_search(query: str) -> str:
    """Search the web using DDGS with fallback backends."""
    backends = ("duckduckgo", "brave", "yahoo", "bing")

    for backend in backends:
        try:
            with DDGS(timeout=15) as ddgs:
                results = list(ddgs.text(query, max_results=5, backend=backend))
            if results:
                return "\n".join(
                    f"- {r.get('title', '')}: {r.get('body', '')} ({r.get('href', '')})"
                    for r in results
                )
        except Exception:
            continue

    return "Web search temporarily unavailable; proceed with existing context."