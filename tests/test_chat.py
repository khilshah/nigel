"""Tests for chat functionality with tool support."""

from unittest.mock import patch

from server import OllamaServer


def test_chat_returns_response_without_tools():
    """Should return response when no tools are called."""
    server = OllamaServer()
    with patch.object(server, "_call_chat", return_value=("Hello there!", [])):
        result, tools_used = server.chat("Hi")
        assert result == "Hello there!"
        assert tools_used == []


def test_chat_executes_tool_and_returns_response():
    """Should execute tool and return final response."""
    server = OllamaServer()

    tool_calls = [{"function": {"name": "web_search", "arguments": {"query": "test"}}}]
    call_results = [
        ("", tool_calls),
        ("Based on search results...", []),
    ]

    with patch.object(server, "_call_chat", side_effect=call_results):
        with patch("server.execute", return_value=("Search results", "`web_search`({})")):
            result, tools_used = server.chat("Search for test")

            assert result == "Based on search results..."
            assert len(tools_used) == 1
