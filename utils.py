"""Utility functions for tool execution."""

import json

from search import WEB_SEARCH_SCHEMA, web_search

TOOLS = [WEB_SEARCH_SCHEMA]


def execute(name: str, args: dict) -> tuple[str, str]:
    """Execute a tool by name. Returns (result, formatted_call)."""
    if isinstance(args, str):
        args = json.loads(args) if args else {}

    if name == "web_search":
        result = web_search(**args)
    else:
        result = f"Unknown tool: {name}"

    formatted = f"`{name}`({json.dumps(args)})"
    return result, formatted
